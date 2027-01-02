import os
import json
import re

q_part1 = [
    {"unit": "บทที่ 7 โปรโตคอล MQTT และการสื่อสารข้อมูลแบบ Publish / Subscribe", "q": "1. โปรโตคอล MQTT (Message Queuing Telemetry Transport) ใช้สถาปัตยกรรมการรับ-ส่งข้อมูลรูปแบบใดเป็นหลัก", "opts": ["Publish / Subscribe ผ่านตัวกลาง MQTT Broker", "Client / Server (Request / Response)", "Peer-to-Peer เชื่อมต่อตรงระหว่างบอร์ดโดยไม่ผ่านตัวกลาง", "Master / Slave ผ่านสายสัญญาณอนุกรม 2 เส้น"], "ans": 0},
    {"unit": "บทที่ 7 โปรโตคอล MQTT และการสื่อสารข้อมูลแบบ Publish / Subscribe", "q": "2. เหตุใดโปรโตคอล MQTT จึงประหยัดพลังงานและแบนด์วิดท์เครือข่ายมากกว่าโปรโตคอล HTTP ในงาน IoT", "opts": ["เพราะ MQTT มีขนาดส่วนหัว (Packet Header) เล็กเพียง 2 ไบต์ และรักษาการเชื่อมต่อค้างไว้", "เพราะ MQTT ไม่ต้องใช้เครือข่าย TCP/IP ในการส่งข้อมูล", "เพราะ MQTT ส่งข้อมูลได้เฉพาะตัวเลขจำนวนเต็มเท่านั้น", "เพราะ MQTT เข้ารหัสข้อมูลทุกแพ็กเก็ตด้วยกุญแจ 2048 บิตโดยอัตโนมัติ"], "ans": 0},
    {"unit": "บทที่ 7 โปรโตคอล MQTT และการสื่อสารข้อมูลแบบ Publish / Subscribe", "q": "3. หมายเลขพอร์ต (Port) มาตรฐานของโปรโตคอล MQTT สำหรับการสื่อสารทั่วไป และการสื่อสารแบบเข้ารหัส SSL/TLS คือข้อใดตามลำดับ", "opts": ["Port 1883 และ Port 8883", "Port 80 และ Port 443", "Port 21 และ Port 22", "Port 5000 และ Port 8080"], "ans": 0},
    {"unit": "บทที่ 7 โปรโตคอล MQTT และการสื่อสารข้อมูลแบบ Publish / Subscribe", "q": "4. ข้อใดกล่าวถูกต้องเกี่ยวกับคุณลักษณะการแยกส่วนการทำงาน (Decoupling) ของระบบ MQTT", "opts": ["ผู้ส่งและผู้รับไม่จำเป็นต้องรู้จัก IP ของกันและกัน เพียงเชื่อมต่อ Broker เดียวกันและใช้ชื่อ Topic ตรงกัน", "ผู้ส่ง (Publisher) ต้องทราบหมายเลข IP Address ของผู้รับ (Subscriber) ทุกเครื่อง", "ผู้ส่ง 1 เครื่องสามารถส่งข้อมูลไปยังผู้รับได้เพียง 1 เครื่องเท่านั้นในเวลาเดียวกัน", "หากปิดเครื่องผู้รับข้อมูล ผู้ส่งจะไม่สามารถส่งข้อมูลขึ้นไปยัง Broker ได้"], "ans": 0},
    {"unit": "บทที่ 7 โปรโตคอล MQTT และการสื่อสารข้อมูลแบบ Publish / Subscribe", "q": "5. หากต้องการสมัครรับข้อมูล (Subscribe) ค่าอุณหภูมิของทุกโซนในโรงงาน เช่น factory/zone1/temp และ factory/zone2/temp ควรใช้ Wildcard ในข้อใด", "opts": ["factory/+/temp", "factory/#/temp", "factory/*/temp", "factory/?/temp"], "ans": 0},
    {"unit": "บทที่ 7 โปรโตคอล MQTT และการสื่อสารข้อมูลแบบ Publish / Subscribe", "q": "6. ข้อใดคือหลักการใช้งานที่ถูกต้องของสัญลักษณ์ Multi-level Wildcard (#) ในระบบ MQTT", "opts": ["วางไว้ตำแหน่งท้ายสุดของ Topic เท่านั้น เช่น skntc/lab/group1/#", "วางไว้ตำแหน่งเริ่มต้นของ Topic เช่น #/iot/temp", "วางไว้ตำแหน่งกึ่งกลางของ Topic เช่น skntc/#/temp", "ใช้แทนตัวอักษรได้เพียง 1 ตัวอักษรเท่านั้น"], "ans": 0},
    {"unit": "บทที่ 7 โปรโตคอล MQTT และการสื่อสารข้อมูลแบบ Publish / Subscribe", "q": "7. หากต้องการส่งค่าอุณหภูมิและความชื้นจากเซนเซอร์ขึ้น Broker ทุกๆ 2 วินาที โดยเน้นความรวดเร็วสูงสุดและยอมรับได้หากมีข้อมูลบางแพ็กเก็ตสูญหาย ควรเลือกใช้ระดับคุณภาพการส่ง (QoS) ใด", "opts": ["QoS 0 (At most once)", "QoS 1 (At least once)", "QoS 2 (Exactly once)", "QoS 3 (Guaranteed delivery)"], "ans": 0},
    {"unit": "บทที่ 7 โปรโตคอล MQTT และการสื่อสารข้อมูลแบบ Publish / Subscribe", "q": "8. การส่งคำสั่งเปิด-ปิดปั๊มน้ำหรือแจ้งเตือนเหตุขัดข้องที่ต้องการรับประกันว่าข้อมูลต้องถึงปลายทางอย่างน้อย 1 ครั้ง (มีแพ็กเก็ต PUBACK ตอบกลับ) ควรเลือกใช้ระดับใด", "opts": ["QoS 1 (At least once)", "QoS 0 (At most once)", "QoS 2 (Exactly once)", "HTTP GET Polling"], "ans": 0},
]
q_part2 = [
    {"unit": "บทที่ 7 โปรโตคอล MQTT และการสื่อสารข้อมูลแบบ Publish / Subscribe", "q": "9. ในโปรแกรมภาษา C/C++ (ไลบรารี PubSubClient บนบอร์ด ESP32) ฟังก์ชันใดทำหน้าที่ดักฟังข้อความขาเข้าจาก Broker และรักษาการเชื่อมต่อให้ทำงานต่อเนื่องตลอดเวลา", "opts": ["client.loop()", "client.publish()", "client.setServer()", "delay(5000)"], "ans": 0},
    {"unit": "บทที่ 7 โปรโตคอล MQTT และการสื่อสารข้อมูลแบบ Publish / Subscribe", "q": "10. ข้อใดคือสาเหตุหลักที่ทำให้บอร์ด ESP32 หลุดการเชื่อมต่อจาก MQTT Broker บ่อยครั้งเมื่อใช้งานไลบรารี PubSubClient", "opts": ["การใช้คำสั่ง delay() นานๆ ในฟังก์ชัน loop() ทำให้ client.loop() ไม่ทำงาน", "การสุ่มชื่อ clientId ไม่ซ้ำกันในฟังก์ชัน reconnect()", "การใช้ฟังก์ชัน millis() จับเวลาส่งข้อมูลแบบ Non-blocking", "การตั้งชื่อ Topic ด้วยตัวพิมพ์เล็กทั้งหมด"], "ans": 0},
    {"unit": "บทที่ 7 โปรโตคอล MQTT และการสื่อสารข้อมูลแบบ Publish / Subscribe", "q": "11. ในการเขียนโปรแกรมภาษา Python (ไลบรารี paho-mqtt) บนบอร์ด Raspberry Pi 5 คำสั่งใดใช้เปิด Background Thread เพื่อจัดการเครือข่ายแยกจากลูปหลัก", "opts": ["client.loop_start()", "client.connect_async()", "client.disconnect()", "msg.payload.decode()"], "ans": 0},
    {"unit": "บทที่ 7 โปรโตคอล MQTT และการสื่อสารข้อมูลแบบ Publish / Subscribe", "q": "12. บนระบบปฏิบัติการ Raspberry Pi OS รุ่นใหม่ (Bookworm ขึ้นไป) เหตุใดจึงแนะนำให้สร้าง Python Virtual Environment (venv) ก่อนติดตั้งไลบรารี paho-mqtt", "opts": ["เพื่อแยกสภาพแวดล้อมการติดตั้งไลบรารีและป้องกันปัญหา Error 'externally-managed-environment'", "เพื่อเพิ่มความเร็วสัญญาณ Wi-Fi ให้รับส่งข้อมูลได้เร็วขึ้น 2 เท่า", "เพราะภาษา Python ไม่สามารถรันไฟล์นามสกุล .py นอกโฟลเดอร์ venv ได้", "เพื่อเปลี่ยนพอร์ตของ MQTT จาก 1883 เป็น 80 โดยอัตโนมัติ"], "ans": 0},
    {"unit": "บทที่ 7 โปรโตคอล MQTT และการสื่อสารข้อมูลแบบ Publish / Subscribe", "q": "13. เมื่อติดตั้งโปรแกรม Mosquitto เป็น Local MQTT Broker บน Raspberry Pi 5 เหตุใดจึงต้องเพิ่มคำสั่ง 'listener 1883' และ 'allow_anonymous true' ในไฟล์ local.conf", "opts": ["เพื่อเปิดรับการเชื่อมต่อจากบอร์ดลูกข่ายในวง LAN และอนุญาตให้ทดสอบโดยไม่ต้องใส่รหัสผ่าน", "เพื่อจำกัดให้เฉพาะเครื่อง Raspberry Pi เท่านั้นที่ส่งข้อความได้", "เพื่อบังคับให้ทุกอุปกรณ์ต้องเข้ารหัสใบรับรอง SSL/TLS ก่อนเชื่อมต่อ", "เพื่อเปลี่ยนหมายเลข IP ของบอร์ดให้เป็น 192.168.1.50 อัตโนมัติ"], "ans": 0},
    {"unit": "บทที่ 7 โปรโตคอล MQTT และการสื่อสารข้อมูลแบบ Publish / Subscribe", "q": "14. หากต้องการกำหนดหมายเลข IP คงที่ (Static IP) ให้กับเครื่อง Raspberry Pi 5 ที่ทำหน้าที่เป็น Local MQTT Broker ควรใช้คำสั่งใดบน Raspberry Pi OS รุ่นใหม่", "opts": ["sudo nmcli หรือ sudo nmtui (NetworkManager)", "sudo i2cdetect -y 1", "mosquitto_pub -h localhost", "pip install paho-mqtt"], "ans": 0},
    {"unit": "บทที่ 7 โปรโตคอล MQTT และการสื่อสารข้อมูลแบบ Publish / Subscribe", "q": "15. โปรแกรม MQTT Explorer มีประโยชน์อย่างไรในการเรียนการสอนและการพัฒนาระบบ IoT", "opts": ["ใช้แสดงโครงสร้าง Topic แบบต้นไม้ ดูค่า Payload แบบเรียลไทม์ และจำลองส่งคำสั่ง Publish เพื่อดีบักระบบ", "ใช้คอมไพล์โค้ดภาษา C/C++ และอัปโหลดเฟิร์มแวร์เข้าสู่บอร์ด ESP32", "ใช้แปลงแรงดันไฟฟ้าจาก 5V เป็น 3.3V ก่อนเข้าขา GPIO ของบอร์ด", "ใช้สำหรับเขียนแบบวงจรพิมพ์ (PCB) และจำลองการทำงานของมอเตอร์"], "ans": 0},
]

all_questions = q_part1 + q_part2

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")
tpl_file = os.path.join(cert_dir, "cert_u6_iot_30104_2017.html")
out_file = os.path.join(cert_dir, "cert_u7_iot_30104_2017.html")
mkdocs_file = os.path.join(base_dir, "mkdocs.yml")

with open(tpl_file, "r", encoding="utf-8") as f:
    tpl_txt = f.read()

q_json = json.dumps(all_questions, ensure_ascii=False)

new_html = tpl_txt.replace(
    "บทที่ 6 : การแสดงผลลัพธ์ผ่านหน้าจอแสดงผล (OLED / LCD Display)",
    "บทที่ 7 : โปรโตคอล MQTT และการสื่อสารข้อมูลแบบ Publish / Subscribe",
)
new_html = re.sub(r"const questions = \[.*?\];", lambda m: f"const questions = {q_json};", new_html, count=1, flags=re.DOTALL)

with open(out_file, "w", encoding="utf-8") as f:
    f.write(new_html)

print(f"✅ สร้างไฟล์ข้อสอบบทที่ 7 วิชา 30104-2017 (1-3-2) สมบูรณ์ 100%: {out_file} ({os.path.getsize(out_file)} bytes)")

# อัปเดตเมนูใน mkdocs.yml ต่อท้าย '- วิดีโอประกอบการเรียนรู้ บทที่ 7: iot/v7.md' (ตรวจจับย่อหน้าอัตโนมัติ)
with open(mkdocs_file, "r", encoding="utf-8") as f:
    yml_lines = f.readlines()

if "cert_u7_iot_30104_2017.html" not in "".join(yml_lines):
    new_lines = []
    for line in yml_lines:
        new_lines.append(line)
        if line.strip() == "- วิดีโอประกอบการเรียนรู้ บทที่ 7: iot/v7.md":
            indent = " " * (len(line) - len(line.lstrip()))
            new_lines.append(f"{indent}- แบบทดสอบประจำบทที่ 7 (15 ข้อ): apps/certificate/cert_u7_iot_30104_2017.html\n")
    with open(mkdocs_file, "w", encoding="utf-8") as f:
        f.writelines(new_lines)
    print("✅ เพิ่มเมนู 'แบบทดสอบประจำบทที่ 7 (15 ข้อ)' ต่อท้าย 'วิดีโอประกอบการเรียนรู้ บทที่ 7: iot/v7.md' ใน mkdocs.yml เรียบร้อยแล้ว!")
