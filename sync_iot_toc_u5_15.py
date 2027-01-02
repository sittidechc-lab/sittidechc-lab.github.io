import os
import re

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
mkdocs_file = os.path.join(base_dir, "mkdocs.yml")

titles = {
    5: "บทที่ 5 การอ่านค่าเซนเซอร์สำหรับงานเกษตรอัจฉริยะและระบบความปลอดภัย",
    6: "บทที่ 6 การแสดงผลลัพธ์ผ่านหน้าจอแสดงผล (OLED / LCD Display)",
    7: "บทที่ 7 พื้นฐานระบบเครือข่ายไร้สาย (Wi-Fi) และการเชื่อมต่ออินเทอร์เน็ต",
    8: "บทที่ 8 โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)",
    9: "บทที่ 9 การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)",
    10: "บทที่ 10 การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)",
    11: "บทที่ 11 ระบบแจ้งเตือนอัจฉริยะและการตั้งเวลาทำงานอัตโนมัติ (Automation & Alert)",
    12: "บทที่ 12 การประยุกต์ใช้งานระบบบ้านอัจฉริยะ (IoT for Smart Home)",
    13: "บทที่ 13 การประยุกต์ใช้งานระบบเกษตรอัจฉริยะ (IoT for Smart Farm)",
    14: "บทที่ 14 ความปลอดภัยทางไซเบอร์และมาตรฐานความปลอดภัยทางไฟฟ้าในระบบ IoT",
    15: "บทที่ 15 โครงงานบูรณาการเทคโนโลยีอินเทอร์เน็ตของสรรพสิ่ง (IoT Integrated Project)",
}

with open(mkdocs_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

in_iot = False
iot_ind = 0
updated = 0
new_lines = []

for line in lines:
    s = line.strip()
    ind = len(line) - len(line.lstrip())
    if s.startswith("- ") and "30104-2017" in s and s.endswith(":"):
        in_iot = True
        iot_ind = ind
    elif in_iot and s.startswith("- ") and ind <= iot_ind:
        in_iot = False

    if in_iot:
        m = re.match(r"^(\s*-\s*)บทที่\s+(\d+)\b.*(:.*)$", line.rstrip("\r\n"))
        if m:
            u_num = int(m.group(2))
            if u_num in titles:
                line = f"{m.group(1)}{titles[u_num]}{m.group(3)}\n"
                updated += 1
                print(f"✅ อัปเดตสารบัญ: {titles[u_num]}")

    new_lines.append(line)

with open(mkdocs_file, "w", encoding="utf-8") as f:
    f.writelines(new_lines)

print(f"\n📚 อัปเดตชื่อเมนูบทที่ 5–15 ใน mkdocs.yml เรียบร้อยทั้งหมด: {updated} บท")
