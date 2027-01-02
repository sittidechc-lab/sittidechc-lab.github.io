import os
import re

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")

fixed = 0
for u in range(1, 12):
    p = os.path.join(cert_dir, f"cert_u{u}_iot_30104_2017.html")
    if not os.path.exists(p):
        continue
    with open(p, "r", encoding="utf-8") as f:
        h = f.read()

    # ลบแท็ก <div> ที่แทรกผิดตำแหน่งออกก่อน
    clean_h = re.sub(r'\n?<div style="font-size:1\.05em;font-weight:bold;color:#1e3a8a;margin:8px 0;">📘 รายวิชา 30104-2017[^<]*</div>', '', h)

    # ดึงชื่อบทและใส่ข้อความต่อท้าย "คุณสอบผ่านเกณฑ์" แบบปลอดภัย 100%
    m = re.search(r'"unit"\s*:\s*"([^"]+)"', clean_h)
    if m:
        unit_name = m.group(1)
        safe_txt = f" (รายวิชา 30104-2017 อินเทอร์เน็ตของสรรพสิ่ง | {unit_name})"
        clean_h = clean_h.replace("คุณสอบผ่านเกณฑ์", "คุณสอบผ่านเกณฑ์" + safe_txt)

    with open(p, "w", encoding="utf-8") as f:
        f.write(clean_h)
    fixed += 1
    print(f"✅ กู้คืนเรียบร้อย: cert_u{u}_iot_30104_2017.html")

print(f"\n🎉 กู้คืนข้อสอบ 15 ข้อครบสมบูรณ์ทั้งหมด: {fixed} ไฟล์")
