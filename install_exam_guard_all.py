import os
import glob
import re

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")

guard_code = """
<!-- KRU_EXAM_GUARD_V1 -->
<style>
  body { -webkit-user-select: none; -moz-user-select: none; -ms-user-select: none; user-select: none; }
  input, textarea { -webkit-user-select: text; -moz-user-select: text; -ms-user-select: text; user-select: text; }
  #kruSecretOverlay {
    position: fixed; inset: 0; background: rgba(15, 23, 42, 0.65);
    display: flex; align-items: center; justify-content: center; z-index: 999999;
  }
  #kruSecretBox {
    background: #ffffff; padding: 22px 24px; border-radius: 12px; width: 90%; max-width: 360px;
    box-shadow: 0 20px 35px rgba(0,0,0,0.25); font-family: inherit; text-align: center;
  }
  #kruSecretBox h3 { margin: 0 0 8px; color: #1e3a8a; font-size: 1.15em; }
  #kruSecretBox p { margin: 0 0 14px; color: #475569; font-size: 0.92em; }
  #kruSecretInput {
    width: 100%; box-sizing: border-box; padding: 10px 12px; font-size: 1.1em;
    border: 2px solid #cbd5e1; border-radius: 8px; text-align: center; letter-spacing: 3px;
    margin-bottom: 14px; outline: none;
  }
  #kruSecretInput:focus { border-color: #2563eb; }
  .kru-secret-btns { display: flex; gap: 10px; justify-content: center; }
  .kru-secret-btns button {
    flex: 1; padding: 9px 14px; border: none; border-radius: 8px; font-size: 0.95em;
    font-weight: bold; cursor: pointer;
  }
  #kruSecretOk { background: #1d4ed8; color: #fff; }
  #kruSecretCancel { background: #e2e8f0; color: #334155; }
</style>
<script>
(function() {
  const TEACHER_SECRET = "skntc2570";
  let teacherUnlocked = false;
  let tabSwitchCount = 0;
  let examSubmitted = false;
  const examStartTime = Date.now();

  function formatDuration(ms) {
    const totalSec = Math.max(1, Math.floor(ms / 1000));
    const mins = Math.floor(totalSec / 60);
    const secs = totalSec % 60;
    return `${String(mins).padStart(2, '0')} นาที ${String(secs).padStart(2, '0')} วินาที`;
  }

  function runTeacherAutoSolve() {
    teacherUnlocked = true;
    document.body.style.userSelect = "text";
    const nameEl = document.getElementById("studentName");
    const infoEl = document.getElementById("studentInfo");
    if (nameEl && (!nameEl.value || nameEl.value.trim() === TEACHER_SECRET)) {
      nameEl.value = "นายทดสอบ ระบบตรวจคะแนน (ผู้สอน)";
    }
    if (infoEl && !infoEl.value) {
      infoEl.value = "ผู้สอนตรวจระบบ | วิทยาลัยเทคนิคสกลนคร";
    }
    if (typeof questions !== "undefined" && Array.isArray(questions)) {
      questions.forEach((item, idx) => {
        const arr = item.shuffled || item.options || item.opts || [];
        let correctIdx = arr.findIndex(opt => opt && opt.isCorrect);
        if (correctIdx === -1 && typeof item.ans === "number") correctIdx = item.ans;
        const radio = document.querySelector(`input[name="q${idx}"][value="${correctIdx}"]`);
        if (radio) radio.checked = true;
      });
    }
    if (typeof submitQuiz === "function" && !examSubmitted) {
      submitQuiz();
    }
  }

  function showTeacherModal() {
    if (document.getElementById("kruSecretOverlay")) return;
    const overlay = document.createElement("div");
    overlay.id = "kruSecretOverlay";
    overlay.innerHTML = `
      <div id="kruSecretBox">
        <h3>🔐 โหมดผู้สอน (ตรวจระบบ)</h3>
        <p>กรุณากรอกรหัสลับเพื่อปลดล็อกและตรวจคำตอบอัตโนมัติ</p>
        <input type="password" id="kruSecretInput" placeholder="•••••••••" autocomplete="off" />
        <div class="kru-secret-btns">
          <button type="button" id="kruSecretCancel">ยกเลิก</button>
          <button type="button" id="kruSecretOk">ตกลง (OK)</button>
        </div>
      </div>
    `;
    document.body.appendChild(overlay);
    const inp = document.getElementById("kruSecretInput");
    const closeModal = () => overlay.remove();
    const verifySecret = () => {
      const val = inp.value;
      closeModal();
      if (val === TEACHER_SECRET) {
        runTeacherAutoSolve();
      } else if (val !== "") {
        alert("❌ รหัสลับไม่ถูกต้อง");
      }
    };
    inp.focus();
    inp.addEventListener("keydown", function(ev) {
      if (ev.key === "Enter") { ev.preventDefault(); verifySecret(); }
      if (ev.key === "Escape") { ev.preventDefault(); closeModal(); }
    });
    document.getElementById("kruSecretOk").addEventListener("click", verifySecret);
    document.getElementById("kruSecretCancel").addEventListener("click", closeModal);
  }

  document.addEventListener("contextmenu", function(e) {
    if (!teacherUnlocked) e.preventDefault();
  });

  document.addEventListener("dragstart", function(e) {
    if (!teacherUnlocked) e.preventDefault();
  });

  document.addEventListener("keydown", function(e) {
    if (e.ctrlKey && e.altKey && e.key.toLowerCase() === "k") {
      e.preventDefault();
      showTeacherModal();
      return;
    }
    if (teacherUnlocked) return;
    const isInput = e.target && ["INPUT", "TEXTAREA"].includes(e.target.tagName);
    if (
      e.key === "F12" ||
      (e.ctrlKey && e.shiftKey && ["i", "j", "c"].includes(e.key.toLowerCase())) ||
      (e.ctrlKey && ["u", "c", "x", "s", "p"].includes(e.key.toLowerCase())) ||
      (e.ctrlKey && e.key.toLowerCase() === "a" && !isInput)
    ) {
      e.preventDefault();
    }
  });

  document.addEventListener("input", function(e) {
    if (e.target && e.target.id === "studentName" && e.target.value.trim() === TEACHER_SECRET) {
      runTeacherAutoSolve();
    }
  });

  document.addEventListener("visibilitychange", function() {
    if (document.hidden && !teacherUnlocked && !examSubmitted) {
      tabSwitchCount++;
      if (tabSwitchCount >= 3) {
        alert("⚠️ ตรวจพบการสลับหน้าจอครบ 3 ครั้ง ระบบจะส่งคำตอบของคุณทันที!");
        if (typeof submitQuiz === "function") submitQuiz();
      } else {
        alert(`⚠️ คำเตือนครั้งที่ ${tabSwitchCount}/3 : ห้ามสลับแท็บหรือออกจากหน้าต่างขณะทำข้อสอบ (หากครบ 3 ครั้งระบบจะบังคับส่งข้อสอบทันที)`);
      }
    }
  });

  window.addEventListener("DOMContentLoaded", function() {
    if (typeof window.submitQuiz === "function") {
      const origSubmit = window.submitQuiz;
      window.submitQuiz = function() {
        const res = origSubmit.apply(this, arguments);
        const resultBox = document.getElementById("result") || document.querySelector(".result-box, #resultBox, #scoreCard");
        if (resultBox && resultBox.innerHTML.trim() !== "") {
          examSubmitted = true;
          if (!resultBox.innerHTML.includes("เวลาที่ใช้ทำข้อสอบ")) {
            const usedTime = formatDuration(Date.now() - examStartTime);
            const nowStr = new Date().toLocaleString("th-TH");
            resultBox.insertAdjacentHTML(
              "beforeend",
              `<div style="margin-top:10px;padding:8px 12px;background:#f1f5f9;border-radius:6px;font-size:0.92em;color:#334155;">⏱️ <b>เวลาที่ใช้ทำข้อสอบ:</b> ${usedTime} | <b>ส่งเมื่อ:</b> ${nowStr}</div>`
            );
          }
        }
        return res;
      };
    }
  });
})();
</script>
"""

files = sorted(glob.glob(os.path.join(cert_dir, "*.html")))
updated = 0

for p in files:
    with open(p, "r", encoding="utf-8") as f:
        h = f.read()

    if "KRU_EXAM_GUARD_V1" in h:
        h = re.sub(r"<!-- KRU_EXAM_GUARD_V1 -->.*?</script>\s*", "", h, flags=re.DOTALL)

    if "</body>" in h:
        new_h = h.replace("</body>", guard_code + "\n</body>")
        with open(p, "w", encoding="utf-8") as f:
            f.write(new_h)
        updated += 1

print(f"🔐 อัปเกรดป๊อปอัปกรอกรหัสลับผู้สอนแบบซ่อนตัวอักษร (•••••) สำเร็จทั้งหมด: {updated} ไฟล์")
