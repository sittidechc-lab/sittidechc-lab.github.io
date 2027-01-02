import os
import glob
import re

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")

rw_script = """
<!-- KRU_MARK_RW_ONLY_V1 -->
<style>
  .kru-status-badge {
    display: inline-block; margin-left: 8px; padding: 2px 10px;
    border-radius: 999px; font-size: 0.85em; font-weight: bold; vertical-align: middle;
  }
  .kru-badge-right { background: #dcfce7; color: #166534; border: 1px solid #86efac; }
  .kru-badge-wrong { background: #fee2e2; color: #991b1b; border: 1px solid #fca5a5; }
  .kru-opt-right { background-color: #dcfce7 !important; border-color: #22c55e !important; color: #14532d !important; font-weight: 600; }
  .kru-opt-wrong { background-color: #fee2e2 !important; border-color: #ef4444 !important; color: #7f1d1d !important; }
</style>
<script>
(function() {
  function applyRightWrongMarks() {
    if (typeof questions === "undefined" || !Array.isArray(questions)) return;

    // 1. ล้างสีเขียว/แดง และข้อความเฉลยเดิมทั้งหมดออกก่อน
    document.querySelectorAll(".correct, .incorrect, .wrong, .ans-correct, .ans-wrong").forEach(el => {
      el.classList.remove("correct", "incorrect", "wrong", "ans-correct", "ans-wrong");
      el.style.backgroundColor = "";
      el.style.borderColor = "";
      el.style.color = "";
    });
    document.querySelectorAll(".explanation, .feedback, .correct-answer-text, .kru-status-badge").forEach(el => {
      el.remove();
    });

    // 2. ตรวจรายข้อและติดป้าย ✅ ตอบถูก / ❌ ตอบผิด โดยไม่เฉลยข้อที่ถูกเมื่อตอบผิด
    questions.forEach((item, idx) => {
      const radios = Array.from(document.querySelectorAll(`input[name="q${idx}"]`));
      if (!radios.length) return;

      const arr = item.shuffled || item.options || item.opts || [];
      let correctIdx = arr.findIndex(opt => opt && opt.isCorrect);
      if (correctIdx === -1 && typeof item.ans === "number") correctIdx = item.ans;

      let chosenIdx = -1;
      radios.forEach((r, rIdx) => {
        const val = r.value !== "" ? parseInt(r.value, 10) : rIdx;
        if (r.checked) chosenIdx = val;
        const lbl = r.closest("label") || r.parentElement;
        if (lbl) {
          lbl.classList.remove("kru-opt-right", "kru-opt-wrong");
          lbl.style.backgroundColor = "";
          lbl.style.borderColor = "";
          lbl.style.color = "";
        }
      });

      const isRight = (chosenIdx !== -1 && chosenIdx === correctIdx);

      // ติดสีเฉพาะตัวเลือกที่นักเรียนเลือก (ไม่ชี้ข้อถูกถ้าตอบผิด)
      radios.forEach((r, rIdx) => {
        const val = r.value !== "" ? parseInt(r.value, 10) : rIdx;
        const lbl = r.closest("label") || r.parentElement;
        if (!lbl) return;
        if (r.checked) {
          lbl.classList.add(isRight ? "kru-opt-right" : "kru-opt-wrong");
        }
      });

      // หาหัวข้อคำถามเพื่อแปะป้าย ✅ หรือ ❌
      const card = radios[0].closest(".question-card, .q-card, .question-box, .quiz-item, .card") || radios[0].parentElement.parentElement;
      if (card) {
        const titleEl = card.querySelector(".question-text, .q-title, h3, h4, p, strong") || card.firstElementChild;
        if (titleEl) {
          const badge = document.createElement("span");
          badge.className = "kru-status-badge " + (isRight ? "kru-badge-right" : "kru-badge-wrong");
          badge.textContent = isRight ? "✅ ตอบถูก" : "❌ ตอบผิด";
          titleEl.appendChild(badge);
        }
      }
    });
  }

  window.addEventListener("DOMContentLoaded", function() {
    if (typeof window.submitQuiz === "function") {
      const prevSubmit = window.submitQuiz;
      window.submitQuiz = function() {
        const res = prevSubmit.apply(this, arguments);
        setTimeout(applyRightWrongMarks, 30);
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

    # ลบ KRU_HIDE_ANSWERS (ถ้าเคยใส่ไว้) และอัปเดต KRU_MARK_RW_ONLY_V1
    h = re.sub(r"<!-- KRU_HIDE_ANSWERS -->.*?</style>\s*", "", h, flags=re.DOTALL)
    h = re.sub(r"<!-- KRU_MARK_RW_ONLY_V1 -->.*?</script>\s*", "", h, flags=re.DOTALL)

    if "</body>" in h:
        new_h = h.replace("</body>", rw_script + "\n</body>")
        with open(p, "w", encoding="utf-8") as f:
            f.write(new_h)
        updated += 1

print(f"✅ ติดตั้งระบบแสดงเฉพาะเครื่องหมาย ✅ ตอบถูก / ❌ ตอบผิด (ไม่เฉลยข้อที่ถูก) สำเร็จ: {updated} ไฟล์")
