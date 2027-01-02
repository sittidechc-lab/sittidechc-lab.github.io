import os
import glob
import re

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")

cooldown_code = r"""
<!-- KRU_COOLDOWN_ATTEMPT_V1 -->
<script>
(function() {
  const COOLDOWN_SEC = 180; // หน่วงเวลา 3 นาที (180 วินาที) ก่อนสอบใหม่
  const pageKey = "kru_exam_" + location.pathname.replace(/[^a-zA-Z0-9]/g, "_");
  const attemptKey = pageKey + "_attempts";
  const lockUntilKey = pageKey + "_lock_until";

  let attempts = parseInt(localStorage.getItem(attemptKey) || "0", 10);

  function isTeacherMode() {
    return document.body && document.body.style.userSelect === "text";
  }

  function updateRetryButtonsAndOverlay() {
    if (isTeacherMode()) return;
    const lockUntil = parseInt(localStorage.getItem(lockUntilKey) || "0", 10);
    const remain = Math.ceil((lockUntil - Date.now()) / 1000);
    const resultBox = document.getElementById("result") || document.querySelector(".result-box, #resultBox, #scoreCard");
    const hasResult = resultBox && resultBox.innerHTML.trim() !== "";

    if (remain > 0) {
      const m = String(Math.floor(remain / 60)).padStart(2, "0");
      const s = String(remain % 60).padStart(2, "0");

      if (hasResult) {
        // ล็อกปุ่มทำแบบทดสอบใหม่อีกครั้ง พร้อมนับถอยหลังบนปุ่มโดยตรง
        document.querySelectorAll("button").forEach(btn => {
          const txt = btn.textContent || "";
          if (txt.includes("ทำแบบทดสอบใหม่") || txt.includes("ทำใหม่") || btn.dataset.kruRetryBtn) {
            btn.dataset.kruRetryBtn = "1";
            btn.disabled = true;
            btn.removeAttribute("onclick");
            btn.style.background = "#94a3b8";
            btn.style.cursor = "not-allowed";
            btn.textContent = `⏳ กรุณาทบทวนบทเรียน รอ ${m}:${s} จึงจะสอบใหม่ได้`;
          }
        });
      } else {
        // กรณีกด F5 รีเฟรชหน้าเว็บระหว่างติดคูลดาวน์ ให้ขึ้นหน้าจอล็อกนับถอยหลัง
        let banner = document.getElementById("kruCooldownOverlay");
        if (!banner) {
          banner = document.createElement("div");
          banner.id = "kruCooldownOverlay";
          banner.style.cssText = "position:fixed;inset:0;background:rgba(15,23,42,0.94);color:#fff;z-index:999998;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:24px;";
          document.body.appendChild(banner);
        }
        banner.innerHTML = `
          <div style="max-width:440px;background:#1e293b;padding:28px 24px;border-radius:14px;border:1px solid #334155;">
            <div style="font-size:2.4em;margin-bottom:8px;">⏳</div>
            <h2 style="margin:0 0 10px;color:#fbbf24;">กรุณาทบทวนบทเรียนก่อนสอบใหม่</h2>
            <p style="margin:0 0 16px;color:#cbd5e1;line-height:1.6;">เพื่อป้องกันการเดาคำตอบซ้ำ ระบบกำหนดให้ทบทวนใบความรู้ก่อนเริ่มทำแบบทดสอบรอบถัดไป</p>
            <div style="font-size:2em;font-weight:bold;color:#38bdf8;margin-bottom:14px;">${m} : ${s}</div>
            <p style="margin:0;font-size:0.88em;color:#94a3b8;">สถิติการเข้าสอบวิชานี้ของคุณ: ครั้งที่ ${attempts}</p>
          </div>
        `;
      }
      setTimeout(updateRetryButtonsAndOverlay, 1000);
    } else {
      const banner = document.getElementById("kruCooldownOverlay");
      if (banner) banner.remove();

      document.querySelectorAll("button[data-kru-retry-btn='1']").forEach(btn => {
        btn.disabled = false;
        btn.style.background = "#16a34a";
        btn.style.cursor = "pointer";
        btn.textContent = "🔄 ทำแบบทดสอบใหม่อีกครั้ง";
        btn.onclick = function() { location.reload(); };
      });
    }
  }

  window.addEventListener("DOMContentLoaded", function() {
    updateRetryButtonsAndOverlay();

    if (typeof window.submitQuiz === "function") {
      const prevSubmit = window.submitQuiz;
      window.submitQuiz = function() {
        const res = prevSubmit.apply(this, arguments);
        const resultBox = document.getElementById("result") || document.querySelector(".result-box, #resultBox, #scoreCard");
        if (resultBox && resultBox.innerHTML.trim() !== "") {
          if (!resultBox.dataset.attemptCounted) {
            attempts += 1;
            localStorage.setItem(attemptKey, String(attempts));
            resultBox.dataset.attemptCounted = "1";

            // เริ่มจับเวลาคูลดาวน์ 3 นาทีทันทีที่กดส่งข้อสอบ (ยกเว้นโหมดผู้สอน)
            if (!isTeacherMode()) {
              localStorage.setItem(lockUntilKey, String(Date.now() + COOLDOWN_SEC * 1000));
            }
          }

          if (!resultBox.innerHTML.includes("ครั้งที่เข้าสอบ")) {
            const badgeColor = attempts === 1 ? "#15803d" : (attempts <= 2 ? "#b45309" : "#b91c1c");
            resultBox.insertAdjacentHTML(
              "beforeend",
              `<div style="margin-top:8px;padding:7px 12px;background:#fffbeb;border:1px solid #fde68a;border-radius:6px;font-size:0.95em;color:${badgeColor};">📌 <b>ครั้งที่เข้าสอบ:</b> ครั้งที่ ${attempts}</div>`
            );
          }

          setTimeout(updateRetryButtonsAndOverlay, 50);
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

    h = re.sub(r"<!-- KRU_COOLDOWN_ATTEMPT_V1 -->.*?</script>\s*", "", h, flags=re.DOTALL)

    if "</body>" in h:
        new_h = h.replace("</body>", cooldown_code + "\n</body>")
        with open(p, "w", encoding="utf-8") as f:
            f.write(new_h)
        updated += 1

print(f"⏳ อัปเกรดระบบคูลดาวน์ 3 นาทีให้ล็อกปุ่มสอบใหม่ทันทีหลังกดส่ง สำเร็จ: {updated} ไฟล์")
