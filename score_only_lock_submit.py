import os
import glob
import re

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")

score_only_code = r"""
<!-- KRU_SCORE_ONLY_LOCK_V1 -->
<style>
  .correct, .incorrect, .wrong, .ans-correct, .ans-wrong, .kru-opt-right, .kru-opt-wrong {
    background-color: transparent !important;
    border-color: #e2e8f0 !important;
    color: inherit !important;
    font-weight: normal !important;
  }
  .explanation, .feedback, .correct-answer-text, .kru-status-badge {
    display: none !important;
  }
</style>
<script>
(function() {
  function wipeAllAnswerHighlights() {
    // 1. ล็อกปุ่มตัวเลือกทั้งหมดและล้างสีเขียว/แดงที่ตัวเลือก (label / div ครอบตัวเลือก)
    document.querySelectorAll('input[type="radio"]').forEach(r => {
      r.disabled = true;
      const targets = [r.parentElement, r.parentElement ? r.parentElement.parentElement : null];
      targets.forEach(el => {
        if (!el || el.querySelectorAll('input[type="radio"]').length > 1) return;
        Array.from(el.classList).forEach(cls => {
          if (/correct|wrong|incorrect|right|ans|green|red|pass|fail|highlight|selected/i.test(cls)) {
            el.classList.remove(cls);
          }
        });
        el.style.background = "";
        el.style.backgroundColor = "";
        el.style.border = "";
        el.style.borderColor = "";
        el.style.color = "";
        el.style.fontWeight = "";

        // ลบป้าย ✅ ❌ หรือข้อความเฉลยที่แทรกในตัวเลือก
        el.querySelectorAll('span, small, b, strong, div').forEach(child => {
          if (child.querySelector('input[type="radio"]')) return;
          const t = child.textContent || "";
          if (/[✅❌✔✖]|เฉลย|คำตอบที่ถูก|ถูกต้อง|ตอบผิด/.test(t)) {
            child.remove();
          }
        });
        el.childNodes.forEach(node => {
          if (node.nodeType === Node.TEXT_NODE && node.nodeValue) {
            node.nodeValue = node.nodeValue.replace(/\s*(\(เฉลย\)|\(คำตอบที่ถูก\)|✅|❌|✔|✖)\s*/g, "");
          }
        });
      });
    });

    // 2. ลบกล่องอธิบายเฉลยใต้ข้อคำถาม (ยกเว้นกล่องสรุปผลคะแนน #result)
    const resultBox = document.getElementById("result") || document.querySelector(".result-box, #resultBox, #scoreCard");
    document.querySelectorAll(".explanation, .feedback, .correct-answer-text, .kru-status-badge, [id^='exp'], [id^='ans'], [id^='feedback']").forEach(el => {
      if (resultBox && (el === resultBox || resultBox.contains(el))) return;
      el.remove();
    });

    // 3. ล็อกปุ่มส่งข้อสอบ และตั้งปุ่มทำใหม่ให้รีโหลดสุ่มข้อสอบใหม่
    document.querySelectorAll('button').forEach(btn => {
      const txt = btn.textContent || "";
      if (txt.includes("ส่งคำตอบ") || txt.includes("ตรวจผลคะแนน")) {
        btn.disabled = true;
        btn.style.opacity = "0.55";
        btn.style.cursor = "not-allowed";
      }
      if (txt.includes("ทำแบบทดสอบใหม่") || txt.includes("ทำใหม่")) {
        btn.onclick = function(e) {
          e.preventDefault();
          location.reload();
        };
      }
    });

    // 4. ปรับข้อความแนะนำในการ์ดสรุปผลคะแนน
    if (resultBox) {
      resultBox.innerHTML = resultBox.innerHTML.replace(
        /สามารถเลื่อนขึ้นไปตรวจสอบเฉลย[^<]*/g,
        "ระบบแสดงเฉพาะคะแนนรวม (หากต้องการสอบแก้ตัว กรุณากดปุ่มด้านล่างเพื่อสุ่มข้อสอบใหม่)"
      );
    }
  }

  window.addEventListener("DOMContentLoaded", function() {
    if (typeof window.submitQuiz === "function") {
      const prevSubmit = window.submitQuiz;
      window.submitQuiz = function() {
        const res = prevSubmit.apply(this, arguments);
        const resultBox = document.getElementById("result") || document.querySelector(".result-box, #resultBox, #scoreCard");
        if (resultBox && resultBox.innerHTML.trim() !== "") {
          wipeAllAnswerHighlights();
          setTimeout(wipeAllAnswerHighlights, 30);
          setTimeout(wipeAllAnswerHighlights, 150);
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

    h = re.sub(r"<!-- KRU_HIDE_ANSWERS -->.*?</style>\s*", "", h, flags=re.DOTALL)
    h = re.sub(r"<!-- KRU_MARK_RW_ONLY_V1 -->.*?</script>\s*", "", h, flags=re.DOTALL)
    h = re.sub(r"<!-- KRU_SCORE_ONLY_LOCK_V1 -->.*?</script>\s*", "", h, flags=re.DOTALL)

    if "</body>" in h:
        new_h = h.replace("</body>", score_only_code + "\n</body>")
        with open(p, "w", encoding="utf-8") as f:
            f.write(new_h)
        updated += 1

print(f"🧹 ล้างแถบสีเขียว/แดงและเฉลยรายข้อออกจากทุกวิชา สำเร็จทั้งหมด: {updated} ไฟล์")
