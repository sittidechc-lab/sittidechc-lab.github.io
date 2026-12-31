import os
import json
import re

q_part1 = [
    {"unit": "บทที่ 6 การเชื่อมต่อเครือข่ายไร้สาย Wi-Fi และโปรโตคอล HTTP / Web Server", "q": "1. โมดูลรับ-ส่งสัญญาณไร้สาย Wi-Fi ที่ติดตั้งอยู่ภายในบอร์ด ESP32 รองรับมาตรฐานและย่านความถี่ใด", "opts": ["IEEE 802.11 b/g/n ความถี่ 2.4 GHz", "IEEE 802.11 ac ความถี่ 5 GHz เท่านั้น", "IEEE 802.15.4 ความถี่ 915 MHz", "Bluetooth 5.0 ความถี่ 60 GHz"], "ans": 0},
    {"unit": "บทที่ 6 การเชื่อมต่อเครือข่ายไร้สาย Wi-Fi และโปรโตคอล HTTP / Web Server", "q": "2. หากต้องการให้บอร์ด ESP32 ทำหน้าที่เป็นอุปกรณ์ลูกข่ายเชื่อมต่อเข้ากับเราเตอร์ Wi-Fi ของวิทยาลัยเพื่อส่งข้อมูลขึ้นอินเทอร์เน็ต ต้องกำหนดโหมดด้วยคำสั่งใด", "opts": ["WiFi.mode(WIFI_STA);", "WiFi.mode(WIFI_AP);", "WiFi.mode(WIFI_OFF);", "WiFi.softAP();"], "ans": 0},
    {"unit": "บทที่ 6 การเชื่อมต่อเครือข่ายไร้สาย Wi-Fi และโปรโตคอล HTTP / Web Server", "q": "3. ในกรณีที่นำบอร์ด ESP32 ไปติดตั้งควบคุมอุปกรณ์ในพื้นที่ที่ไม่มีเราเตอร์ Wi-Fi และต้องการให้สมาร์ตโฟนเชื่อมต่อตรงเข้ากับบอร์ด ESP32 ควรเลือกใช้โหมดใด", "opts": ["Access Point Mode (WIFI_AP)", "Station Mode (WIFI_STA)", "Deep Sleep Mode", "Ethernet Bridge Mode"], "ans": 0},
    {"unit": "บทที่ 6 การเชื่อมต่อเครือข่ายไร้สาย Wi-Fi และโปรโตคอล HTTP / Web Server", "q": "4. เมื่อกำหนดให้บอร์ด ESP32 ทำงานในโหมด Access Point (WIFI_AP) โดยไม่ได้ตั้งค่า IP เอง บอร์ดจะมีหมายเลข IP Address มาตรฐานคือข้อใด", "opts": ["192.168.4.1", "127.0.0.1", "192.168.1.1", "10.0.0.1"], "ans": 0},
    {"unit": "บทที่ 6 การเชื่อมต่อเครือข่ายไร้สาย Wi-Fi และโปรโตคอล HTTP / Web Server", "q": "5. เมื่อบอร์ด ESP32 เปิดใช้งานฟังก์ชัน Wi-Fi ร่วมกับการอ่านค่าเซนเซอร์แอนะล็อก (ADC) ควรเลือกใช้ขา GPIO กลุ่มใดจึงจะไม่เกิดข้อขัดแย้งของฮาร์ดแวร์", "opts": ["กลุ่ม ADC1 (GPIO 32–39)", "กลุ่ม ADC2 (GPIO 0, 2, 4, 12–15, 25–27)", "ขา TX0 และ RX0 เท่านั้น", "ขา SPI Flash (GPIO 6–11)"], "ans": 0},
    {"unit": "บทที่ 6 การเชื่อมต่อเครือข่ายไร้สาย Wi-Fi และโปรโตคอล HTTP / Web Server", "q": "6. โปรโตคอล HTTP ใช้รูปแบบการสื่อสารและหมายเลขพอร์ต (Port) มาตรฐานในข้อใด", "opts": ["แบบ Request - Response ผ่านพอร์ต 80", "แบบ Peer-to-Peer ผ่านพอร์ต 21", "แบบ Publish - Subscribe ผ่านพอร์ต 1883", "แบบ Broadcast ผ่านพอร์ต 22"], "ans": 0},
    {"unit": "บทที่ 6 การเชื่อมต่อเครือข่ายไร้สาย Wi-Fi และโปรโตคอล HTTP / Web Server", "q": "7. ข้อใดคือความแตกต่างที่สำคัญระหว่างเมธอด HTTP GET และ HTTP POST", "opts": ["GET ส่งข้อมูลแนบท้าย URL หลังเครื่องหมาย ? ส่วน POST ส่งข้อมูลซ่อนในส่วนเนื้อหา (Request Body)", "GET ใช้ส่งรหัสผ่านได้ปลอดภัยกว่า POST เสมอ", "POST ใช้ได้เฉพาะกับเครือข่ายแบบมีสาย LAN เท่านั้น", "GET ส่งข้อมูลได้ไม่จำกัดขนาด ส่วน POST ส่งได้ไม่เกิน 8 ไบต์"], "ans": 0},
    {"unit": "บทที่ 6 การเชื่อมต่อเครือข่ายไร้สาย Wi-Fi และโปรโตคอล HTTP / Web Server", "q": "8. หากเครื่องแม่ข่าย (Web Server) ตอบกลับรหัสสถานะ HTTP Status Code เป็น '200 OK' หมายความว่าอย่างไร", "opts": ["เครื่องแม่ข่ายได้รับคำร้องและประมวลผลสำเร็จเรียบร้อย", "ไม่พบเส้นทาง URL ที่ร้องขอบนเซิร์ฟเวอร์", "รูปแบบคำร้องหรือพารามิเตอร์ที่ส่งไปไม่ถูกต้อง", "เซิร์ฟเวอร์ปิดปรับปรุงชั่วคราว"], "ans": 0},
]
q_part2 = [
    {"unit": "บทที่ 6 การเชื่อมต่อเครือข่ายไร้สาย Wi-Fi และโปรโตคอล HTTP / Web Server", "q": "9. เมื่อผู้ใช้พิมพ์ที่อยู่ URL ของบอร์ด ESP32 ผิดเส้นทาง เช่น พิมพ์ /motor ทั้งที่โปรแกรมกำหนดไว้เพียง /on และ /off เซิร์ฟเวอร์จะตอบกลับด้วยรหัสสถานะใด", "opts": ["404 Not Found", "200 OK", "301 Moved", "500 Internal Error"], "ans": 0},
    {"unit": "บทที่ 6 การเชื่อมต่อเครือข่ายไร้สาย Wi-Fi และโปรโตคอล HTTP / Web Server", "q": "10. ในการเขียนโปรแกรมสร้าง Embedded Web Server ด้วยไลบรารีบน ESP32 คำสั่งใดทำหน้าที่ผูกเส้นทาง URL เข้ากับฟังก์ชันทำงาน", "opts": ["server.on(\"/on\", handleOn);", "server.begin();", "server.send(200, \"text/html\", html);", "WiFi.localIP();"], "ans": 0},
    {"unit": "บทที่ 6 การเชื่อมต่อเครือข่ายไร้สาย Wi-Fi และโปรโตคอล HTTP / Web Server", "q": "11. เหตุใดในฟังก์ชัน loop() ของโปรแกรม Embedded Web Server บน ESP32 จึงต้องมีคำสั่ง server.handleClient(); อยู่เสมอ", "opts": ["เพื่อคอยตรวจสอบและรับคำร้อง HTTP Request ที่ส่งมาจากเว็บเบราว์เซอร์ตลอดเวลา", "เพื่อรีสตาร์ตบอร์ด ESP32 ทุกๆ 1 วินาที", "เพื่อตัดการเชื่อมต่อ Wi-Fi เมื่อไม่มีคนใช้งาน", "เพื่อล้างหน่วยความจำ Flash ของบอร์ด"], "ans": 0},
    {"unit": "บทที่ 6 การเชื่อมต่อเครือข่ายไร้สาย Wi-Fi และโปรโตคอล HTTP / Web Server", "q": "12. คำสั่ง WiFi.localIP() ในโค้ด Arduino IDE สำหรับบอร์ด ESP32 มีหน้าที่ทำอะไร", "opts": ["อ่านค่าหมายเลข IP Address ที่บอร์ด ESP32 ได้รับมาจากเราเตอร์เพื่อนำไปพิมพ์ในเบราว์เซอร์", "ตั้งค่าหมายเลข IP Address แบบคงที่ให้เราเตอร์", "ค้นหารหัสผ่านของเครือข่าย Wi-Fi อัตโนมัติ", "ตรวจสอบความเร็วในการดาวน์โหลดอินเทอร์เน็ต"], "ans": 0},
    {"unit": "บทที่ 6 การเชื่อมต่อเครือข่ายไร้สาย Wi-Fi และโปรโตคอล HTTP / Web Server", "q": "13. ในการควบคุมโมดูลรีเลย์แบบ Active Low ที่ต่ออยู่กับขา GPIO 26 ของบอร์ด ESP32 หากต้องการสั่ง 'เปิดการทำงานของรีเลย์' ต้องใช้คำสั่งใด", "opts": ["digitalWrite(26, LOW);", "digitalWrite(26, HIGH);", "analogRead(26);", "pinMode(26, INPUT);"], "ans": 0},
    {"unit": "บทที่ 6 การเชื่อมต่อเครือข่ายไร้สาย Wi-Fi และโปรโตคอล HTTP / Web Server", "q": "14. ในการเขียนโปรแกรมสร้าง Web Server ด้วยภาษา Python (Flask) บนบอร์ด Raspberry Pi 4B เหตุใดคำสั่ง app.run() จึงต้องกำหนดพารามิเตอร์ host=\"0.0.0.0\"", "opts": ["เพื่อเปิดรับการเชื่อมต่อจากสมาร์ตโฟนหรือคอมพิวเตอร์เครื่องอื่นในวง Wi-Fi เดียวกันได้", "เพื่อปิดกั้นไม่ให้เครื่องอื่นเข้าถึงหน้าเว็บ", "เพื่อเปลี่ยนพอร์ตมาตรฐานจาก 5000 เป็น 80", "เพื่อบังคับให้ใช้เฉพาะสาย LAN เท่านั้น"], "ans": 0},
    {"unit": "บทที่ 6 การเชื่อมต่อเครือข่ายไร้สาย Wi-Fi และโปรโตคอล HTTP / Web Server", "q": "15. หากนักศึกษาเชื่อมต่อบอร์ด ESP32 เข้ากับ Wi-Fi สำเร็จและได้หมายเลข IP 192.168.1.105 แต่เมื่อนำสมาร์ตโฟนเปิดเบราว์เซอร์พิมพ์ http://192.168.1.105 กลับเข้าหน้าเว็บไม่ได้ สาเหตุใดมีโอกาสเกิดขึ้นมากที่สุด", "opts": ["สมาร์ตโฟนไม่ได้เชื่อมต่ออยู่ในวงเครือข่าย Wi-Fi เดียวกันกับบอร์ด ESP32 (เช่น เปิดใช้เน็ตมือถือ 4G/5G อยู่)", "สาย USB ที่จ่ายไฟให้บอร์ด ESP32 สั้นเกินไป", "จอแสดงผลของสมาร์ตโฟนมีขนาดเล็กเกินไป", "บอร์ด ESP32 ไม่รองรับภาษา HTML"], "ans": 0},
]

all_questions = q_part1 + q_part2

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")
tpl_file = os.path.join(cert_dir, "cert_u5_iot_30104_2017.html")
out_file = os.path.join(cert_dir, "cert_u6_iot_30104_2017.html")
mkdocs_file = os.path.join(base_dir, "mkdocs.yml")

with open(tpl_file, "r", encoding="utf-8") as f:
    tpl_txt = f.read()

q_json = json.dumps(all_questions, ensure_ascii=False)

new_html = tpl_txt.replace(
    "บทที่ 5 : เซนเซอร์ตรวจจับระยะทาง การเคลื่อนไหว และการแสดงผลบนจอ OLED / LCD I2C",
    "บทที่ 6 : การเชื่อมต่อเครือข่ายไร้สาย Wi-Fi และโปรโตคอล HTTP / Web Server",
)
new_html = re.sub(r"const questions = \[.*?\];", lambda m: f"const questions = {q_json};", new_html, count=1, flags=re.DOTALL)

with open(out_file, "w", encoding="utf-8") as f:
    f.write(new_html)

print(f"✅ สร้างไฟล์ข้อสอบบทที่ 6 วิชา 30104-2017 (1-3-2) สมบูรณ์ 100%: {out_file} ({os.path.getsize(out_file)} bytes)")

# อัปเดตเมนูใน mkdocs.yml ต่อท้าย '- วิดีโอประกอบการเรียนรู้ บทที่ 6: iot/v6.md' (ตรวจจับย่อหน้าอัตโนมัติ)
with open(mkdocs_file, "r", encoding="utf-8") as f:
    yml_lines = f.readlines()

if "cert_u6_iot_30104_2017.html" not in "".join(yml_lines):
    new_lines = []
    for line in yml_lines:
        new_lines.append(line)
        if line.strip() == "- วิดีโอประกอบการเรียนรู้ บทที่ 6: iot/v6.md":
            indent = " " * (len(line) - len(line.lstrip()))
            new_lines.append(f"{indent}- แบบทดสอบประจำบทที่ 6 (15 ข้อ): apps/certificate/cert_u6_iot_30104_2017.html\n")
    with open(mkdocs_file, "w", encoding="utf-8") as f:
        f.writelines(new_lines)
    print("✅ เพิ่มเมนู 'แบบทดสอบประจำบทที่ 6 (15 ข้อ)' ต่อท้าย 'วิดีโอประกอบการเรียนรู้ บทที่ 6: iot/v6.md' ใน mkdocs.yml เรียบร้อยแล้ว!")
