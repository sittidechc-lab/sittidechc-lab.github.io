import os
import json
import re

q_part1 = [
    {"unit": "บทที่ 1 คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต", "q": "1. ข้อใดคือลำดับวงจรการทำงานพื้นฐาน (IPOS Cycle) ของระบบคอมพิวเตอร์ที่ถูกต้อง", "opts": ["Output → Process → Input → Storage", "Input → Process → Output → Storage", "Storage → Output → Input → Process", "Process → Input → Storage → Output"], "ans": 1},
    {"unit": "บทที่ 1 คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต", "q": "2. หน่วยย่อยภายในซีพียู (CPU) ที่ทำหน้าที่คำนวณทางคณิตศาสตร์และเปรียบเทียบทางตรรกศาสตร์คือส่วนใด", "opts": ["Control Unit (CU)", "Arithmetic Logic Unit (ALU)", "Read Only Memory (ROM)", "Power Supply Unit (PSU)"], "ans": 1},
    {"unit": "บทที่ 1 คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต", "q": "3. ข้อใดจัดเป็นซอฟต์แวร์ระบบ (System Software) ทั้งหมด", "opts": ["Windows 11, Linux, macOS", "Microsoft Word, Canva, AutoCAD", "Google Chrome, CapCut, Excel", "Zoom, Line, TikTok"], "ans": 0},
    {"unit": "บทที่ 1 คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต", "q": "4. องค์ประกอบใดของระบบคอมพิวเตอร์ที่หมายถึง 'ผู้ใช้งาน ช่างเทคนิค และนักพัฒนาระบบ'", "opts": ["Hardware", "Software", "Peopleware", "Procedure"], "ans": 2},
    {"unit": "บทที่ 1 คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต", "q": "5. เทคโนโลยีดิจิทัลใช้การเข้ารหัสข้อมูลพื้นฐานในรูปแบบเลขฐานใด", "opts": ["เลขฐานสอง (0 และ 1)", "เลขฐานแปด (0 ถึง 7)", "เลขฐานสิบ (0 ถึง 9)", "เลขฐานสิบหก (0 ถึง F)"], "ans": 0},
    {"unit": "บทที่ 1 คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต", "q": "6. การทำงานร่วมกันแก้ไขไฟล์เอกสารออนไลน์พร้อมกันหลายคนผ่าน Google Workspace หรือ Microsoft 365 อาศัยเทคโนโลยีใดเป็นหลัก", "opts": ["Cloud Computing", "Virtual Reality", "3D Printing", "Blockchain"], "ans": 0},
    {"unit": "บทที่ 1 คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต", "q": "7. โรงงานอุตสาหกรรมติดตั้งเซนเซอร์ตรวจวัดอุณหภูมิและกระแสไฟฟ้าของมอเตอร์ แล้วส่งข้อมูลแจ้งเตือนเข้าสมาร์ตโฟนอัตโนมัติ เป็นการประยุกต์ใช้เทคโนโลยีใด", "opts": ["Internet of Things (IoT)", "Desktop Publishing", "Word Processing", "Optical Character Recognition"], "ans": 0},
    {"unit": "บทที่ 1 คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต", "q": "8. คุณลักษณะสำคัญ 3 ประการ (3Vs) ของข้อมูลขนาดใหญ่ (Big Data) ประกอบด้วยข้อใด", "opts": ["Virus, Voltage, Vacuum", "Volume, Velocity, Variety", "Visual, Voice, Video", "Version, Virtual, Valid"], "ans": 1},
]
q_part2 = [
    {"unit": "บทที่ 1 คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต", "q": "9. เทคโนโลยีการจัดเก็บข้อมูลแบบกระจายศูนย์ที่มีความโปร่งใส ตรวจสอบย้อนกลับได้ และแก้ไขปลอมแปลงย้อนหลังได้ยากคือข้อใด", "opts": ["Blockchain", "Local Area Network", "Defragmenter", "Spreadsheet"], "ans": 0},
    {"unit": "บทที่ 1 คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต", "q": "10. สมรรถนะด้านดิจิทัล (Digital Literacy) ตามมาตรฐานสนับสนุนการทำงานด้านการใช้ดิจิทัล ระดับ 3 ครอบคลุมมิติสำคัญในข้อใด", "opts": ["การใช้งาน การเข้าใจและประเมิน การสร้างสรรค์และสื่อสาร และความปลอดภัยทางไซเบอร์", "การซ่อมเมนบอร์ดและบัดกรีชิปไอซีเท่านั้น", "การเล่นเกมออนไลน์และการสตรีมมิงเท่านั้น", "การเขียนภาษาเครื่องด้วยเลขฐานสองเพียงอย่างเดียว"], "ans": 0},
    {"unit": "บทที่ 1 คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต", "q": "11. การเชื่อมต่อหูฟังไร้สายผ่าน Bluetooth หรือการแชร์ Hotspot จากสมาร์ตโฟนไปยังโน้ตบุ๊กในระยะไม่เกิน 10 เมตร จัดเป็นเครือข่ายประเภทใด", "opts": ["PAN (Personal Area Network)", "LAN (Local Area Network)", "MAN (Metropolitan Area Network)", "WAN (Wide Area Network)"], "ans": 0},
    {"unit": "บทที่ 1 คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต", "q": "12. ระบบเครือข่ายคอมพิวเตอร์ภายในอาคารสำนักงานหรือภายในวิทยาลัยเดียวกัน จัดเป็นเครือข่ายประเภทใด", "opts": ["PAN", "LAN", "MAN", "WAN"], "ans": 1},
    {"unit": "บทที่ 1 คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต", "q": "13. ระบบใดบนอินเทอร์เน็ตที่ทำหน้าที่แปลงชื่อโดเมน (เช่น www.vec.go.th) ให้เป็นหมายเลข IP Address เพื่อเชื่อมต่อกับเครื่องแม่ข่าย", "opts": ["DNS (Domain Name System)", "URL (Uniform Resource Locator)", "HTML (HyperText Markup Language)", "USB (Universal Serial Bus)"], "ans": 0},
    {"unit": "บทที่ 1 คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต", "q": "14. สัญลักษณ์รูปแม่กุญแจและคำว่า 'https://' หน้าชื่อเว็บไซต์ในแถบที่อยู่ (Address Bar) บ่งบอกถึงสิ่งใด", "opts": ["เว็บไซต์นี้มีการเข้ารหัสข้อมูล (SSL/TLS) เพื่อความปลอดภัยในการรับ-ส่งข้อมูล", "เว็บไซต์นี้ปิดปรับปรุงห้ามเข้าใช้งาน", "เว็บไซต์นี้เป็นโปรแกรมดาวน์โหลดเกมฟรี", "เว็บไซต์นี้ไม่ต้องใช้อินเทอร์เน็ตในการเปิด"], "ans": 0},
    {"unit": "บทที่ 1 คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต", "q": "15. หากต้องการสืบค้นเฉพาะไฟล์เอกสารนามสกุล PDF เรื่อง 'คู่มือการติดตั้งโซลาร์เซลล์' ควรพิมพ์คำค้นใน Google อย่างไร", "opts": ["\"คู่มือการติดตั้งโซลาร์เซลล์\" filetype:pdf", "\"คู่มือการติดตั้งโซลาร์เซลล์\" site:pdf", "\"คู่มือการติดตั้งโซลาร์เซลล์\" -pdf", "\"คู่มือการติดตั้งโซลาร์เซลล์\" OR pdf"], "ans": 0},
]

all_questions = q_part1 + q_part2

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")
tpl_file = os.path.join(cert_dir, "cert_u15_iot_30104_2017.html")
out_file = os.path.join(cert_dir, "cert_u1_digital_30001_1003.html")
mkdocs_file = os.path.join(base_dir, "mkdocs.yml")

with open(tpl_file, "r", encoding="utf-8") as f:
    tpl_txt = f.read()

q_json = json.dumps(all_questions, ensure_ascii=False)

new_html = (
    tpl_txt.replace("30104-2017 อินเทอร์เน็ตของสรรพสิ่ง", "30001-1003 การประยุกต์ใช้เทคโนโลยีดิจิทัลในอาชีพ")
    .replace("30104-2017", "30001-1003")
    .replace("อินเทอร์เน็ตของสรรพสิ่ง", "การประยุกต์ใช้เทคโนโลยีดิจิทัลในอาชีพ")
    .replace("(1-3-2)", "(2-2-3)")
    .replace("บทที่ 15 : โครงงานบูรณาการเทคโนโลยีอินเทอร์เน็ตของสรรพสิ่ง (IoT Integrated Project)", "บทที่ 1 : คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต")
    .replace("บทที่ 15 โครงงานบูรณาการเทคโนโลยีอินเทอร์เน็ตของสรรพสิ่ง (IoT Integrated Project)", "บทที่ 1 คอมพิวเตอร์ เทคโนโลยีดิจิทัล และอินเทอร์เน็ต")
)
new_html = re.sub(r"const questions = \[.*?\];", lambda m: f"const questions = {q_json};", new_html, count=1, flags=re.DOTALL)

with open(out_file, "w", encoding="utf-8") as f:
    f.write(new_html)

print(f"✅ สร้างไฟล์ข้อสอบบทที่ 1 วิชา 30001-1003 (2-2-3) สมบูรณ์ 100%: {out_file} ({os.path.getsize(out_file)} bytes)")

# อัปเดตเมนูใน mkdocs.yml ต่อท้าย '- วิดีโอประกอบการเรียนรู้ บทที่ 1: digital/v1.md' (ตรวจจับย่อหน้าอัตโนมัติ)
with open(mkdocs_file, "r", encoding="utf-8") as f:
    yml_lines = f.readlines()

if "cert_u1_digital_30001_1003.html" not in "".join(yml_lines):
    new_lines = []
    for line in yml_lines:
        new_lines.append(line)
        if line.strip() == "- วิดีโอประกอบการเรียนรู้ บทที่ 1: digital/v1.md":
            indent = " " * (len(line) - len(line.lstrip()))
            new_lines.append(f"{indent}- แบบทดสอบประจำบทที่ 1 (15 ข้อ): apps/certificate/cert_u1_digital_30001_1003.html\n")
    with open(mkdocs_file, "w", encoding="utf-8") as f:
        f.writelines(new_lines)
    print("✅ เพิ่มเมนู 'แบบทดสอบประจำบทที่ 1 (15 ข้อ)' ต่อท้าย 'วิดีโอประกอบการเรียนรู้ บทที่ 1: digital/v1.md' ใน mkdocs.yml เรียบร้อยแล้ว!")
