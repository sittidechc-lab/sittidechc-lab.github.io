import os
import json
import re

q_part1 = [
    {"unit": "บทที่ 10 การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)", "q": "1. ข้อใดคือหน้าที่หลักของ Blynk Cloud ในสถาปัตยกรรมแพลตฟอร์ม Blynk IoT?", "opts": ["เป็นเซิร์ฟเวอร์ตัวกลางซิงโครไนซ์ข้อมูลระหว่างบอร์ดฮาร์ดแวร์กับสมาร์ตโฟนแบบเรียลไทม์", "ทำหน้าที่เป็นตัวต้านทานแบ่งแรงดันให้เซนเซอร์", "ใช้คอมไพล์ซอร์สโค้ดภาษา C++ แทน Arduino IDE", "ใช้ขยายสัญญาณ Wi-Fi จาก 2.4 GHz เป็น 5 GHz"], "ans": 0},
    {"unit": "บทที่ 10 การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)", "q": "2. ข้อมูลประจำตัวคู่ใดที่บอร์ด ESP32 ต้องใช้เพื่อยืนยันสิทธิ์เชื่อมต่อกับโครงการบน Blynk Cloud?", "opts": ["BLYNK_TEMPLATE_ID และ BLYNK_AUTH_TOKEN", "SSID และ Subnet Mask", "MAC Address และ Gateway IP", "Write API Key และ Channel ID"], "ans": 0},
    {"unit": "บทที่ 10 การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)", "q": "3. ช่องทางรับ-ส่งข้อมูลเสมือนระหว่างแอปพลิเคชัน Blynk กับซอร์สโค้ดในบอร์ด ESP32 เรียกว่าอะไร?", "opts": ["Datastreams (Virtual Pins : V0–V255)", "Physical Pins", "Analog Channels", "Serial Ports"], "ans": 0},
    {"unit": "บทที่ 10 การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)", "q": "4. บรรทัดคำสั่ง #define BLYNK_TEMPLATE_ID และ #define BLYNK_AUTH_TOKEN ควรวางไว้ตำแหน่งใดของโค้ด?", "opts": ["บรรทัดบนสุดของโปรแกรม ก่อนคำสั่ง #include ไลบรารี Blynk", "ภายในฟังก์ชัน void setup() หลัง Serial.begin()", "ภายในฟังก์ชัน void loop() ก่อน Blynk.run()", "บรรทัดล่างสุดของโปรแกรม"], "ans": 0},
    {"unit": "บทที่ 10 การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)", "q": "5. ฟังก์ชันใดในไลบรารี Blynk ที่จะทำงานอัตโนมัติเมื่อผู้ใช้กดปุ่มหรือเลื่อนสไลเดอร์บนสมาร์ตโฟน?", "opts": ["BLYNK_WRITE(V0)", "Blynk.virtualWrite(V0)", "Blynk.begin()", "timer.setInterval()"], "ans": 0},
    {"unit": "บทที่ 10 การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)", "q": "6. ภายในฟังก์ชัน BLYNK_WRITE(V0) หากต้องการอ่านค่าจำนวนเต็ม (0 หรือ 1) ที่ส่งมาจากปุ่มกดบนแอปฯ ต้องใช้คำสั่งใด?", "opts": ["param.asInt()", "digitalRead(V0)", "analogRead(V0)", "Blynk.read(V0)"], "ans": 0},
    {"unit": "บทที่ 10 การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)", "q": "7. หากบอร์ด ESP32 อ่านค่าอุณหภูมิได้ 29.5 °C และต้องการส่งขึ้นไปแสดงบนวิดเจ็ต Gauge ที่ผูกกับขา V1 ต้องใช้คำสั่งใด?", "opts": ["Blynk.virtualWrite(V1, 29.5);", "BLYNK_WRITE(V1, 29.5);", "digitalWrite(V1, 29.5);", "Serial.write(V1, 29.5);"], "ans": 0},
    {"unit": "บทที่ 10 การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)", "q": "8. เหตุใดจึงห้ามใช้คำสั่ง delay(5000); ในฟังก์ชัน void loop() เมื่อเขียนโปรแกรมเชื่อมต่อกับ Blynk Cloud?", "opts": ["ขัดขวางการทำงานของ Blynk.run() ส่งผลให้บอร์ดขึ้นสถานะ Offline", "ทำให้หลอด LED ขาดทันที", "ทำให้รหัส Auth Token เปลี่ยนแปลงอัตโนมัติ", "ทำให้ Wi-Fi เปลี่ยนคลื่นความถี่เป็น 5 GHz"], "ans": 0},
]
q_part2 = [
    {"unit": "บทที่ 10 การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)", "q": "9. เครื่องมือใดในไลบรารี Blynk ที่ใช้ตั้งเวลาเรียกฟังก์ชันอ่านค่าเซนเซอร์ทุก 2 วินาทีโดยไม่ขัดขวางการเชื่อมต่อ?", "opts": ["BlynkTimer", "WatchdogTimer", "DelayLoop", "SleepMode"], "ans": 0},
    {"unit": "บทที่ 10 การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)", "q": "10. หากต้องการปรับความสว่างของหลอด LED (PWM 8-bit) ผ่านวิดเจ็ต Slider บนแอปฯ Blynk ควรกำหนดค่า Min และ Max ของ Datastream เป็นเท่าใด?", "opts": ["Min = 0, Max = 255", "Min = 0, Max = 1", "Min = 0, Max = 4095", "Min = -100, Max = 100"], "ans": 0},
    {"unit": "บทที่ 10 การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)", "q": "11. วิดเจ็ต (Widget) ใดบนแอปพลิเคชัน Blynk เหมาะสำหรับแสดงกราฟแนวโน้มอุณหภูมิและความชื้นย้อนหลัง?", "opts": ["SuperChart", "Button", "Slider", "Joystick"], "ans": 0},
    {"unit": "บทที่ 10 การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)", "q": "12. หากต่อโมดูลรีเลย์แบบ Active Low เข้ากับขา GPIO 26 และต้องการให้รีเลย์ 'เปิดทำงาน' เมื่อรับค่า cmd == 1 จากแอปฯ ต้องเขียนคำสั่งใด?", "opts": ["digitalWrite(26, LOW);", "digitalWrite(26, HIGH);", "analogWrite(26, 255);", "pinMode(26, INPUT);"], "ans": 0},
    {"unit": "บทที่ 10 การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)", "q": "13. ชนิดข้อมูล (Data Type) ใดใน Datastream ที่เหมาะสมที่สุดสำหรับเก็บค่าอุณหภูมิทศนิยม เช่น 28.75 °C?", "opts": ["Double", "Integer", "String", "Boolean"], "ans": 0},
    {"unit": "บทที่ 10 การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)", "q": "14. ข้อใดคือหน้าที่ของคำสั่ง timer.setInterval(2000L, sendSensorData); ในฟังก์ชัน setup()?", "opts": ["ตั้งเวลาให้เรียกทำงานฟังก์ชัน sendSensorData ทุกๆ 2,000 มิลลิวินาที (2 วินาที)", "หน่วงเวลาเปิดเครื่องนาน 2,000 วินาที", "ส่งข้อมูลซ้ำ 2,000 ครั้งแล้วหยุดทำงาน", "รีเซ็ตบอร์ด ESP32 ทุก 2 นาที"], "ans": 0},
    {"unit": "บทที่ 10 การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)", "q": "15. หากอัปโหลดโค้ดสำเร็จและ Serial Monitor แสดงว่าเชื่อมต่อ Wi-Fi ได้แล้ว แต่แอปพลิเคชัน Blynk ยังขึ้นสถานะ Offline ควรตรวจสอบจุดใดเป็นอันดับแรก?", "opts": ["ความถูกต้องของรหัส BLYNK_TEMPLATE_ID และ BLYNK_AUTH_TOKEN รวมถึงการเชื่อมต่ออินเทอร์เน็ตของสมาร์ตโฟน/เราเตอร์", "สีของตัวต้านทานที่ต่อกับหลอด LED", "ความสว่างของหน้าจอสมาร์ตโฟน", "ขนาดของสาย USB ที่ใช้จ่ายไฟ"], "ans": 0},
]

all_questions = q_part1 + q_part2

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")
tpl_file = os.path.join(cert_dir, "cert_u9_iot_30104_2017.html")
out_file = os.path.join(cert_dir, "cert_u10_iot_30104_2017.html")
mkdocs_file = os.path.join(base_dir, "mkdocs.yml")

with open(tpl_file, "r", encoding="utf-8") as f:
    tpl_txt = f.read()

q_json = json.dumps(all_questions, ensure_ascii=False)

new_html = tpl_txt.replace(
    "บทที่ 9 : การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)",
    "บทที่ 10 : การสร้างแอปพลิเคชันควบคุมและแสดงผลผ่านแพลตฟอร์ม IoT (Blynk IoT)",
)
new_html = re.sub(r"const questions = \[.*?\];", lambda m: f"const questions = {q_json};", new_html, count=1, flags=re.DOTALL)

with open(out_file, "w", encoding="utf-8") as f:
    f.write(new_html)

print(f"✅ สร้างไฟล์ข้อสอบบทที่ 10 วิชา 30104-2017 (1-3-2) สมบูรณ์ 100%: {out_file} ({os.path.getsize(out_file)} bytes)")

# อัปเดตเมนูใน mkdocs.yml ต่อท้าย '- วิดีโอประกอบการเรียนรู้ บทที่ 10: iot/v10.md' (ตรวจจับย่อหน้าอัตโนมัติ)
with open(mkdocs_file, "r", encoding="utf-8") as f:
    yml_lines = f.readlines()

if "cert_u10_iot_30104_2017.html" not in "".join(yml_lines):
    new_lines = []
    for line in yml_lines:
        new_lines.append(line)
        if line.strip() == "- วิดีโอประกอบการเรียนรู้ บทที่ 10: iot/v10.md":
            indent = " " * (len(line) - len(line.lstrip()))
            new_lines.append(f"{indent}- แบบทดสอบประจำบทที่ 10 (15 ข้อ): apps/certificate/cert_u10_iot_30104_2017.html\n")
    with open(mkdocs_file, "w", encoding="utf-8") as f:
        f.writelines(new_lines)
    print("✅ เพิ่มเมนู 'แบบทดสอบประจำบทที่ 10 (15 ข้อ)' ต่อท้าย 'วิดีโอประกอบการเรียนรู้ บทที่ 10: iot/v10.md' ใน mkdocs.yml เรียบร้อยแล้ว!")
