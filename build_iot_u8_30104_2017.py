import os
import json
import re

q_part1 = [
    {"unit": "บทที่ 8 โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)", "q": "1. โปรโตคอล HTTP REST API ใช้โครงสร้างการสื่อสารรูปแบบใดระหว่างอุปกรณ์ IoT กับเครื่องแม่ข่าย", "opts": ["Request - Response", "Publish - Subscribe", "Peer - to - Peer", "Token - Ring"], "ans": 0},
    {"unit": "บทที่ 8 โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)", "q": "2. หากต้องการส่งข้อมูลชุดใหญ่ในรูปแบบ JSON โดยซ่อนข้อมูลไว้ในส่วนเนื้อหา (Request Body) ไม่ให้แสดงบนแถบ URL ควรเลือกใช้ HTTP Method ใด", "opts": ["POST", "GET", "HEAD", "OPTIONS"], "ans": 0},
    {"unit": "บทที่ 8 โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)", "q": "3. รหัสสถานะตอบกลับ HTTP Status Code ใด แสดงว่าเครื่องแม่ข่ายได้รับคำร้องและประมวลผลสำเร็จเรียบร้อย", "opts": ["200 OK", "400 Bad Request", "401 Unauthorized", "404 Not Found"], "ans": 0},
    {"unit": "บทที่ 8 โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)", "q": "4. หากบอร์ด ESP32 ส่งคำร้อง HTTP แล้วได้รับรหัสสถานะ 404 Not Found เกิดจากสาเหตุใด", "opts": ["ไม่พบเส้นทาง URL Endpoint ที่ระบุบนเซิร์ฟเวอร์", "รหัสผ่าน Wi-Fi ไม่ถูกต้อง", "โครงสร้าง JSON ใส่ปีกกาเกิน", "แรงดันไฟเลี้ยงบอร์ดไม่เพียงพอ"], "ans": 0},
    {"unit": "บทที่ 8 โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)", "q": "5. ข้อใดคือจุดเด่นสำคัญที่ทำให้โปรโตคอล MQTT เหมาะสมกับงาน IoT มากกว่าโปรโตคอล HTTP", "opts": ["มีส่วนหัวเริ่มต้นเพียง 2 ไบต์ ประหยัดพลังงานและตอบสนองแบบเรียลไทม์", "มีส่วนหัว (Header) ขนาดใหญ่ถึง 1,000 ไบต์", "ต้องคอยส่งคำร้องถามซ้ำ (Polling) ตลอดเวลา", "ใช้รับ-ส่งไฟล์วิดีโอความละเอียดสูงได้ดี"], "ans": 0},
    {"unit": "บทที่ 8 โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)", "q": "6. ในสถาปัตยกรรมของโปรโตคอล MQTT ส่วนประกอบใดทำหน้าที่เป็นเซิร์ฟเวอร์ตัวกลางคอยรับและคัดกรองกระจายข้อมูลตามหัวข้อ (Topic)", "opts": ["MQTT Broker", "Publisher", "Subscriber", "Web Browser"], "ans": 0},
    {"unit": "บทที่ 8 โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)", "q": "7. พอร์ตมาตรฐาน (Default Port) ของการเชื่อมต่อโปรโตคอล MQTT แบบทั่วไป (ไม่เข้ารหัส) คือพอร์ตหมายเลขใด", "opts": ["Port 1883", "Port 80", "Port 443", "Port 8883"], "ans": 0},
    {"unit": "บทที่ 8 โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)", "q": "8. หากต้องการลงทะเบียนรับข้อมูลอุณหภูมิจากทุกห้องภายในโรงเรือน โดยใช้โครงสร้าง Topic ว่า farm/+/temp สัญลักษณ์ + หมายถึงข้อใด", "opts": ["Single-level Wildcard แทนชื่อหัวข้อเพียง 1 ระดับชั้นในตำแหน่งนั้น", "Multi-level Wildcard แทนชื่อหัวข้อทุกระดับชั้นที่อยู่ถัดไปทั้งหมด", "การบวกค่าอุณหภูมิทุกห้องเข้าด้วยกันอัตโนมัติ", "การยกเลิกการรับข้อมูลจากหัวข้อนั้น"], "ans": 0},
]
q_part2 = [
    {"unit": "บทที่ 8 โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)", "q": "9. ระดับคุณภาพการส่งข้อมูล (QoS) ระดับใดของ MQTT ที่รับประกันว่าข้อมูลจะถึงปลายทางเพียงครั้งเดียวแน่นอนไม่ซ้ำซ้อน (4-way handshake)", "opts": ["QoS 2 (Exactly once)", "QoS 0 (At most once)", "QoS 1 (At least once)", "QoS 3 (Always once)"], "ans": 0},
    {"unit": "บทที่ 8 โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)", "q": "10. ข้อใดเขียนโครงสร้างข้อมูลรูปแบบ JSON ได้ถูกต้องตามหลักไวยากรณ์", "opts": ["{\"temp\": 28.5, \"status\": \"ON\"}", "{'temp': 28.5, 'status': 'ON'}", "{temp: 28.5; status: ON}", "{\"temp\": 28.5, \"status\": \"ON\",}"], "ans": 0},
    {"unit": "บทที่ 8 โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)", "q": "11. ก่อนส่งข้อมูล JSON ผ่านคำสั่ง http.POST() บนบอร์ด ESP32 ต้องกำหนดค่า HTTP Header ในข้อใดเพื่อให้เซิร์ฟเวอร์ทราบรูปแบบข้อมูล", "opts": ["http.addHeader(\"Content-Type\", \"application/json\");", "http.addHeader(\"Content-Type\", \"text/html\");", "http.addHeader(\"Method\", \"MQTT\");", "http.addHeader(\"Port\", \"1883\");"], "ans": 0},
    {"unit": "บทที่ 8 โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)", "q": "12. ในไลบรารี ArduinoJson คำสั่งใดทำหน้าที่แปลงออบเจกต์ JsonDocument ให้กลายเป็นข้อความ String เพื่อเตรียมส่งออกทางเครือข่าย", "opts": ["serializeJson()", "deserializeJson()", "parseJson()", "encodeText()"], "ans": 0},
    {"unit": "บทที่ 8 โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)", "q": "13. ในการเขียนโปรแกรม MQTT บนบอร์ด ESP32 ด้วยไลบรารี PubSubClient เหตุใดจึงต้องเรียกใช้คำสั่ง client.loop() ภายในฟังก์ชัน loop() ตลอดเวลา", "opts": ["เพื่อรักษาการเชื่อมต่อกับ Broker และคอยดักรับข้อความขาเข้า", "เพื่อล้างค่าตัวแปรในหน่วยความจำ", "เพื่อรีสตาร์ตบอร์ด ESP32 ทุกวินาที", "เพื่อเปลี่ยนหมายเลข IP Address อัตโนมัติ"], "ans": 0},
    {"unit": "บทที่ 8 โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)", "q": "14. เมื่อบอร์ด ESP32 ได้รับข้อความจากหัวข้อ (Topic) ที่สมัครติดตามไว้ในระบบ MQTT ฟังก์ชันใดจะถูกเรียกทำงานโดยอัตโนมัติ", "opts": ["callback()", "setup()", "reconnect()", "publish()"], "ans": 0},
    {"unit": "บทที่ 8 โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)", "q": "15. หากนักศึกษาต้องการใช้โปรแกรมบนเครื่องคอมพิวเตอร์เพื่อตรวจสอบโครงสร้าง Topic ดูค่า Payload แบบเรียลไทม์ และจำลองส่งคำสั่งทดสอบ MQTT ควรเลือกใช้เครื่องมือใด", "opts": ["MQTT Explorer", "Arduino Serial Plotter", "Fritzing", "PuTTY"], "ans": 0},
]

all_questions = q_part1 + q_part2

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")
tpl_file = os.path.join(cert_dir, "cert_u7_iot_30104_2017.html")
out_file = os.path.join(cert_dir, "cert_u8_iot_30104_2017.html")
mkdocs_file = os.path.join(base_dir, "mkdocs.yml")

with open(tpl_file, "r", encoding="utf-8") as f:
    tpl_txt = f.read()

q_json = json.dumps(all_questions, ensure_ascii=False)

new_html = tpl_txt.replace(
    "บทที่ 7 : พื้นฐานระบบเครือข่ายไร้สาย (Wi-Fi) และการเชื่อมต่ออินเทอร์เน็ต",
    "บทที่ 8 : โปรโตคอลการสื่อสารในงาน IoT (HTTP REST API และ MQTT)",
)
new_html = re.sub(r"const questions = \[.*?\];", lambda m: f"const questions = {q_json};", new_html, count=1, flags=re.DOTALL)

with open(out_file, "w", encoding="utf-8") as f:
    f.write(new_html)

print(f"✅ สร้างไฟล์ข้อสอบบทที่ 8 วิชา 30104-2017 (1-3-2) สมบูรณ์ 100%: {out_file} ({os.path.getsize(out_file)} bytes)")

# อัปเดตเมนูใน mkdocs.yml ต่อท้าย '- วิดีโอประกอบการเรียนรู้ บทที่ 8: iot/v8.md' (ตรวจจับย่อหน้าอัตโนมัติ)
with open(mkdocs_file, "r", encoding="utf-8") as f:
    yml_lines = f.readlines()

if "cert_u8_iot_30104_2017.html" not in "".join(yml_lines):
    new_lines = []
    for line in yml_lines:
        new_lines.append(line)
        if line.strip() == "- วิดีโอประกอบการเรียนรู้ บทที่ 8: iot/v8.md":
            indent = " " * (len(line) - len(line.lstrip()))
            new_lines.append(f"{indent}- แบบทดสอบประจำบทที่ 8 (15 ข้อ): apps/certificate/cert_u8_iot_30104_2017.html\n")
    with open(mkdocs_file, "w", encoding="utf-8") as f:
        f.writelines(new_lines)
    print("✅ เพิ่มเมนู 'แบบทดสอบประจำบทที่ 8 (15 ข้อ)' ต่อท้าย 'วิดีโอประกอบการเรียนรู้ บทที่ 8: iot/v8.md' ใน mkdocs.yml เรียบร้อยแล้ว!")
