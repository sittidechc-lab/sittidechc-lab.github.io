import os
import glob
import re

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")

score_only_code = """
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
  function lockAfterSubmit() {
    // 1. ล้างสีไฮไลต์และป้ายเฉลยทั้งหมดออก ให้เหลือเฉพาะคะแนนรวม
    document.querySelectorAll(".correct, .incorrect, .wrong, .ans-correct, .ans-wrong, .kru-opt-right, .kru-opt-wrong").forEach(el => {
      el.classList.remove("correct", "incorrect", "wrong", "ans-correct", "ans-wrong", "kru-opt-right", "kru-opt-wrong");
      el.style.backgroundColor = "";
      el.style.borderColor = "";
      el.style.color = "";
    });
    document.querySelectorAll(".explanation, .feedback, .correct-answer-text, .kru-status-badge").forEach(el => el.remove());

    // 2. ล็อกตัวเลือกทั้งหมดและปุ่มส่ง เพื่อไม่ให้แก้ทีละข้อแล้วกดส่งซ้ำ
    document.querySelectorAll('input[type="radio"]').forEach(r => r.disabled = true);
    document.querySelectorAll('button').forEach(btn => {
      const txt = btn.textContent || "";
      if (txt.includes("ส่งคำตอบ") || txt.includes("ตรวจผลคะแนน")) {
        btn.disabled = true;
        btn.style.opacity = "0.55";
        btn.style.cursor = "not-allowed";
      }
      // 3. ปุ่มทำแบบทดสอบใหม่ ให้รีโหลดหน้าเพื่อสุ่มข้อและตัวเลือกใหม่ทั้งหมด
      if (txt.includes("ทำแบบทดสอบใหม่") || txt.includes("ทำใหม่")) {
        btn.onclick = function(e) {
          e.preventDefault();
          location.reload();
        };
      }
    });

    // ปรับข้อความแนะนำในการ์ดผลคะแนนให้สอดคล้องกับการไม่แสดงเฉลย
    const resultBox = document.getElementById("result") || document.querySelector(".result-box, #resultBox, #scoreCard");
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
          setTimeout(lockAfterSubmit, 20);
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

    # ลบระบบแสดงถูก/ผิดเดิมออกทั้งหมด แล้วใส่ระบบบอกเฉพาะคะแนนรวม + ล็อกหลังส่ง
    h = re.sub(r"<!-- KRU_HIDE_ANSWERS -->.*?</style>\s*", "", h, flags=re.DOTALL)
    h = re.sub(r"<!-- KRU_MARK_RW_ONLY_V1 -->.*?</script>\s*", "", h, flags=re.DOTALL)
    h = re.sub(r"<!-- KRU_SCORE_ONLY_LOCK_V1 -->.*?</script>\s*", "", h, flags=re.DOTALL)

    if "</body>" in h:
        new_h = h.replace("</body>", score_only_code + "\n</body>")
        with open(p, "w", encoding="utf-8") as f:
            f.write(new_h)
        updated += 1

print(f"🔒 ปรับเป็นระบบแจ้งเฉพาะคะแนนรวม + ล็อกตัวเลือกหลังส่ง + สุ่มใหม่เมื่อสอบแก้ตัว สำเร็จ: {updated} ไฟล์")
