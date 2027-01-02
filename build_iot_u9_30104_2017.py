import os
import json
import re

q_part1 = [
    {"unit": "บทที่ 9 การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)", "q": "1. เหตุผลสำคัญที่สุดที่ต้องนำระบบคลาวด์คอมพิวติ้ง (Cloud Computing) มาใช้งานร่วมกับบอร์ดสมองกลฝังตัวขนาดเล็กอย่าง ESP32 คือข้อใด", "opts": ["เพื่อจัดเก็บข้อมูลเซนเซอร์ย้อนหลังระยะยาวและเข้าถึงข้อมูลได้จากทุกที่ผ่านอินเทอร์เน็ต", "เพื่อเพิ่มความเร็วสัญญาณนาฬิกาของซีพียูบนบอร์ด ESP32", "เพื่อแปลงสัญญาณแอนะล็อกเป็นดิจิทัลโดยไม่ต้องต่อวงจรแบ่งแรงดัน", "เพื่อจ่ายแรงดันไฟฟ้าเลี้ยงโมดูลรีเลย์ผ่านระบบไร้สาย"], "ans": 0},
    {"unit": "บทที่ 9 การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)", "q": "2. แพลตฟอร์ม ThingSpeak IoT พัฒนาโดยบริษัทใด และรองรับการวิเคราะห์ข้อมูลร่วมกับเครื่องมือใดได้โดยตรง", "opts": ["MathWorks — วิเคราะห์ข้อมูลขั้นสูงด้วย MATLAB ได้ทันที", "Google — วิเคราะห์ร่วมกับ Google Looker Studio", "Espressif Systems — วิเคราะห์ร่วมกับ ESP-IDF", "Microsoft — วิเคราะห์ร่วมกับ Power BI Desktop เท่านั้น"], "ans": 0},
    {"unit": "บทที่ 9 การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)", "q": "3. ใน 1 Channel (ช่องเก็บข้อมูล) ของแพลตฟอร์ม ThingSpeak สามารถสร้างฟิลด์ (Fields) สำหรับเก็บตัวแปรเซนเซอร์พร้อมกันได้สูงสุดกี่ฟิลด์", "opts": ["8 Fields (Field 1 – Field 8)", "4 Fields (Field 1 – Field 4)", "16 Fields (Field 1 – Field 16)", "ไม่จำกัดจำนวนฟิลด์"], "ans": 0},
    {"unit": "บทที่ 9 การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)", "q": "4. หากต้องการเขียนโค้ดบนบอร์ด ESP32 เพื่อส่งค่าอุณหภูมิและความชื้นขึ้นไปบันทึกบน ThingSpeak Channel ต้องใช้รหัสกุญแจใด", "opts": ["Write API Key", "Read API Key", "Channel ID Number", "Wi-Fi WPA2 Password"], "ans": 0},
    {"unit": "บทที่ 9 การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)", "q": "5. ข้อใดกล่าวถึงความสำคัญของการเก็บรักษา Write API Key ได้ถูกต้องที่สุด", "opts": ["ต้องเก็บรักษาเป็นความลับ เพราะผู้ที่ทราบรหัสสามารถส่งข้อมูลปลอมปนลงใน Channel ได้", "ควรเผยแพร่ในเว็บไซต์สาธารณะเพื่อให้ผู้อื่นช่วยทดสอบส่งข้อมูล", "ใช้สำหรับเข้าสู่ระบบบัญชี MathWorks เท่านั้น ไม่มีผลต่อการส่งข้อมูล", "สามารถใช้แทนรหัสผ่าน Wi-Fi Router ได้ทันที"], "ans": 0},
    {"unit": "บทที่ 9 การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)", "q": "6. บัญชีใช้งานฟรี (Free Account) ของ ThingSpeak กำหนดระยะห่างขั้นต่ำในการส่งข้อมูลแต่ละครั้ง (Rate Limit) ไว้ที่เท่าใด", "opts": ["ทุกๆ 15 วินาทีต่อครั้ง (แนะนำให้ตั้งหน่วงเวลา 20 วินาที)", "ทุกๆ 1 วินาทีต่อครั้ง", "ทุกๆ 5 วินาทีต่อครั้ง", "ทุกๆ 60 วินาทีต่อครั้ง"], "ans": 0},
    {"unit": "บทที่ 9 การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)", "q": "7. หากบอร์ด ESP32 ส่งข้อมูลขึ้น ThingSpeak บัญชีฟรีถี่เกินไป (เช่น ทุกๆ 2 วินาที) เซิร์ฟเวอร์จะตอบกลับอย่างไร", "opts": ["ปฏิเสธการบันทึกข้อมูลและคืนค่าเลข 0 กลับมาแทนเลขลำดับ Entry ID", "บันทึกข้อมูลให้ทั้งหมดตามปกติ", "ลบข้อมูลเก่าทั้งหมดใน Channel ทิ้งอัตโนมัติ", "รีสตาร์ตบัญชีผู้ใช้โดยอัตโนมัติ"], "ans": 0},
    {"unit": "บทที่ 9 การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)", "q": "8. เมื่อบอร์ด ESP32 ส่งข้อมูลขึ้น ThingSpeak สำเร็จ เซิร์ฟเวอร์จะคืนรหัส HTTP Status Code และข้อความใดกลับมาใน Payload", "opts": ["HTTP Code 200 และหมายเลขลำดับข้อมูล (Entry ID) ที่เพิ่มขึ้นทีละ 1", "HTTP Code 404 และข้อความ Not Found", "HTTP Code 401 และข้อความ Unauthorized", "HTTP Code 500 และค่าอุณหภูมิเฉลี่ย"], "ans": 0},
]
q_part2 = [
    {"unit": "บทที่ 9 การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)", "q": "9. รูปแบบ URL ที่ถูกต้องสำหรับการส่งค่าอุณหภูมิ 29.5°C เข้าสู่ Field 1 บน ThingSpeak ผ่านคำสั่ง HTTP GET คือข้อใด", "opts": ["http://thingspeak.com", "http://thingspeak.com", "http://thingspeak.com", "http://thingspeak.com"], "ans": 0},
    {"unit": "บทที่ 9 การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)", "q": "10. คำสั่ง http.end(); ในไลบรารี HTTPClient ของบอร์ด ESP32 มีหน้าที่และความสำคัญอย่างไร", "opts": ["ปิดการเชื่อมต่อ TCP/HTTP และคืนพื้นที่หน่วยความจำ RAM เพื่อป้องกันบอร์ดค้างเมื่อทำงานต่อเนื่อง", "ปิดการเชื่อมต่อ Wi-Fi เพื่อประหยัดแบตเตอรี่", "ล้างค่าตัวแปรเซนเซอร์ทั้งหมดให้เป็นศูนย์", "สั่งให้เซิร์ฟเวอร์ ThingSpeak บันทึกไฟล์ CSV"], "ans": 0},
    {"unit": "บทที่ 9 การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)", "q": "11. ในใบงานที่ 9 เหตุใดจึงต้องต่อวงจรแบ่งแรงดันของเซนเซอร์วัดแสง LDR เข้าที่ขา GPIO 35 ของบอร์ด ESP32 แทนขาในกลุ่ม ADC2", "opts": ["เพราะขา GPIO 35 อยู่ในกลุ่ม ADC1 ซึ่งทำงานได้ตามปกติขณะที่เปิดใช้งาน Wi-Fi", "เพราะขา GPIO 35 จ่ายไฟเลี้ยง 5V ได้โดยตรง", "เพราะขาในกลุ่ม ADC2 ไม่สามารถอ่านค่าแรงดันไฟฟ้าได้ในทุกกรณี", "เพราะขา GPIO 35 มีตัวต้านทาน 10kΩ อยู่ภายในบอร์ดแล้ว"], "ans": 0},
    {"unit": "บทที่ 9 การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)", "q": "12. หากต้องการส่งข้อมูลจากบอร์ด Raspberry Pi 4B / 5 ขึ้นแพลตฟอร์ม ThingSpeak ด้วยภาษา Python ควรเลือกใช้ไลบรารีมาตรฐานใด", "opts": ["requests (คำสั่ง requests.get)", "RPi.GPIO", "tkinter", "luma.oled"], "ans": 0},
    {"unit": "บทที่ 9 การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)", "q": "13. ในการส่งข้อมูลจากบอร์ด ESP32 เข้าไปบันทึกในตาราง Google Sheets ต้องเขียนฟังก์ชันหลักชื่อใดใน Google Apps Script เพื่อรับคำร้องขอ HTTP GET", "opts": ["function doGet(e)", "void loop()", "def on_message()", "function saveSQL()"], "ans": 0},
    {"unit": "บทที่ 9 การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)", "q": "14. ข้อใดคือข้อได้เปรียบสำคัญของการส่งข้อมูลเซนเซอร์ไปบันทึกบน Google Sheets ผ่าน Google Apps Script", "opts": ["สามารถประทับวัน-เวลา (Timestamp) อัตโนมัติด้วยคำสั่ง new Date() โดยไม่ต้องต่อโมดูลนาฬิกา RTC เพิ่ม", "สามารถส่งข้อมูลได้ทุกๆ 0.01 วินาทีโดยไม่มีข้อจำกัดโควตา", "ไม่จำเป็นต้องเชื่อมต่ออินเทอร์เน็ตก็ส่งข้อมูลขึ้น Google ได้", "ใช้กับเซนเซอร์วัดอุณหภูมิได้เพียงชนิดเดียว"], "ans": 0},
    {"unit": "บทที่ 9 การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)", "q": "15. หากนักศึกษาต้องการนำข้อมูลประวัติย้อนหลังจาก ThingSpeak ไปคำนวณหาค่าเฉลี่ยและสร้างรายงานในโปรแกรม Microsoft Excel ต้องส่งออกข้อมูลในรูปแบบไฟล์นามสกุลใด", "opts": [".csv (Comma-Separated Values)", ".ino", ".hex", ".mp4"], "ans": 0},
]

all_questions = q_part1 + q_part2

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")
tpl_file = os.path.join(cert_dir, "cert_u8_iot_30104_2017.html")
out_file = os.path.join(cert_dir, "cert_u9_iot_30104_2017.html")
mkdocs_file = os.path.join(base_dir, "mkdocs.yml")

with open(tpl_file, "r", encoding="utf-8") as f:
    tpl_txt = f.read()

q_json = json.dumps(all_questions, ensure_ascii=False)

new_html = tpl_txt.replace(
    "บทที่ 8 : โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)",
    "บทที่ 9 : การส่งข้อมูลเซนเซอร์เข้าสู่ระบบคลาวด์คอมพิวติ้ง (Cloud Computing)",
)
new_html = re.sub(r"const questions = \[.*?\];", lambda m: f"const questions = {q_json};", new_html, count=1, flags=re.DOTALL)

with open(out_file, "w", encoding="utf-8") as f:
    f.write(new_html)

print(f"✅ สร้างไฟล์ข้อสอบบทที่ 9 วิชา 30104-2017 (1-3-2) สมบูรณ์ 100%: {out_file} ({os.path.getsize(out_file)} bytes)")

# อัปเดตเมนูใน mkdocs.yml ต่อท้าย '- วิดีโอประกอบการเรียนรู้ บทที่ 9: iot/v9.md' (ตรวจจับย่อหน้าอัตโนมัติ)
with open(mkdocs_file, "r", encoding="utf-8") as f:
    yml_lines = f.readlines()

if "cert_u9_iot_30104_2017.html" not in "".join(yml_lines):
    new_lines = []
    for line in yml_lines:
        new_lines.append(line)
        if line.strip() == "- วิดีโอประกอบการเรียนรู้ บทที่ 9: iot/v9.md":
            indent = " " * (len(line) - len(line.lstrip()))
            new_lines.append(f"{indent}- แบบทดสอบประจำบทที่ 9 (15 ข้อ): apps/certificate/cert_u9_iot_30104_2017.html\n")
    with open(mkdocs_file, "w", encoding="utf-8") as f:
        f.writelines(new_lines)
    print("✅ เพิ่มเมนู 'แบบทดสอบประจำบทที่ 9 (15 ข้อ)' ต่อท้าย 'วิดีโอประกอบการเรียนรู้ บทที่ 9: iot/v9.md' ใน mkdocs.yml เรียบร้อยแล้ว!")
