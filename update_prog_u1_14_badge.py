import os
import re

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")

updated = 0
for u in range(1, 15):
    p = os.path.join(cert_dir, f"cert_u{u}_prog_30104_2008.html")
    if not os.path.exists(p):
        continue
    with open(p, "r", encoding="utf-8") as f:
        h = f.read()

    m = re.search(r'"unit"\s*:\s*"([^"]+)"', h)
    if not m:
        continue
    unit_name = m.group(1)

    safe_txt = f" (รายวิชา 30104-2008 การเขียนโปรแกรมคอมพิวเตอร์ในงานควบคุมไฟฟ้า | {unit_name})"
    if safe_txt in h:
        continue

    new_h = h.replace("คุณสอบผ่านเกณฑ์", "คุณสอบผ่านเกณฑ์" + safe_txt)
    if new_h != h:
        with open(p, "w", encoding="utf-8") as f:
            f.write(new_h)
        updated += 1
        print(f"✅ อัปเดตเรียบร้อย: cert_u{u}_prog_30104_2008.html -> {unit_name}")

print(f"\n🎉 สรุปอัปเดตข้อความหลังสอบผ่าน วิชา 30104-2008 สำเร็จทั้งหมด: {updated} ไฟล์")
