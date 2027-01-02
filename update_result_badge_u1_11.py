import os
import re

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")

updated = 0
for u in range(1, 12):
    p = os.path.join(cert_dir, f"cert_u{u}_iot_30104_2017.html")
    if not os.path.exists(p):
        continue
    with open(p, "r", encoding="utf-8") as f:
        h = f.read()

    m = re.search(r'"unit"\s*:\s*"([^"]+)"', h)
    if not m:
        continue
    unit_name = m.group(1)

    if unit_name in h.split("ยินดีด้วย")[1]:
        continue

    badge = f'<div style="font-size:1.05em;font-weight:bold;color:#1e3a8a;margin:8px 0;">📘 รายวิชา 30104-2017 อินเทอร์เน็ตของสรรพสิ่ง (1-3-2) | {unit_name}</div>'
    new_h = re.sub(r"([^\n]*ยินดีด้วย[^\n]*\n)", lambda x: x.group(1) + badge + "\n", h, count=1)

    if new_h != h:
        with open(p, "w", encoding="utf-8") as f:
            f.write(new_h)
        updated += 1
        print(f"✅ อัปเดตเรียบร้อย: cert_u{u}_iot_30104_2017.html -> {unit_name}")

print(f"\n🎉 สรุปอัปเดตการ์ดผลคะแนนสำเร็จทั้งหมด: {updated} ไฟล์")
