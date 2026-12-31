import os
import json
import re

q_part1 = [
    {"unit": "บทที่ 5 บริภัณฑ์ไฟฟ้า (Electrical Equipment)", "q": "1. บริภัณฑ์ไฟฟ้าแรงดันปานกลาง (MV) มีพิกัดแรงดันอยู่ในช่วงใด", "opts": ["1 kV ถึง 36 kV", "น้อยกว่า 1 kV", "36 kV ถึง 115 kV", "สูงกว่า 115 kV"], "ans": 0},
    {"unit": "บทที่ 5 บริภัณฑ์ไฟฟ้า (Electrical Equipment)", "q": "2. กับดักฟ้าผ่า (LA) ชนิดใดที่นิยมใช้มากที่สุดในปัจจุบัน", "opts": ["Arrester Without Spark Gap (ZnO)", "Spark Gap Arrester (SiC)", "Horn Gap Arrester", "Oil Immersed Arrester"], "ans": 0},
    {"unit": "บทที่ 5 บริภัณฑ์ไฟฟ้า (Electrical Equipment)", "q": "3. บริภัณฑ์ใดใช้ตัด-ต่อวงจรแรงดันสูงได้เฉพาะ \"ขณะไม่มีโหลด\"", "opts": ["Disconnecting Switch (DS)", "Switch Disconnector (SD)", "Vacuum Circuit Breaker", "SF6 Circuit Breaker"], "ans": 0},
    {"unit": "บทที่ 5 บริภัณฑ์ไฟฟ้า (Electrical Equipment)", "q": "4. กลไก Striker Pin บนฟิวส์แรงดันสูง (HV HRC Fuse) มีหน้าที่อะไร", "opts": ["ดีดตัวไปสั่งให้ Switch Disconnector เปิดวงจรครบ 3 เฟส", "ระบายความร้อนออกจากกระบอกฟิวส์", "แสดงค่ากระแสลัดวงจรสูงสุด", "ล็อกฟิวส์ไม่ให้หลุดออกจากฐาน"], "ans": 0},
    {"unit": "บทที่ 5 บริภัณฑ์ไฟฟ้า (Electrical Equipment)", "q": "5. ข้อใดคือพิกัดกระแสด้านทุติยภูมิมาตรฐานของหม้อแปลงกระแส (CT)", "opts": ["1 A หรือ 5 A", "10 A หรือ 15 A", "100 V หรือ 110 V", "220 V หรือ 380 V"], "ans": 0},
    {"unit": "บทที่ 5 บริภัณฑ์ไฟฟ้า (Electrical Equipment)", "q": "6. รหัสมาตรฐาน ANSI Device No. 87 หมายถึงรีเลย์ป้องกันชนิดใด", "opts": ["Differential Relay", "Overcurrent Relay", "Undervoltage Relay", "Distance Relay"], "ans": 0},
    {"unit": "บทที่ 5 บริภัณฑ์ไฟฟ้า (Electrical Equipment)", "q": "7. การใช้งาน Vacuum CB ผู้ผลิตมักแนะนำให้ติดตั้งอุปกรณ์ใดเสริมเพื่อลด Switching Overvoltage", "opts": ["Surge Absorber (วงจร R-C)", "Buchholz Relay", "Silica Gel Breather", "Cover Mounted Fan"], "ans": 0},
    {"unit": "บทที่ 5 บริภัณฑ์ไฟฟ้า (Electrical Equipment)", "q": "8. สวิตช์เกียร์แรงดันปานกลางตามมาตรฐาน IEC 60298 แบบใดที่กำหนดให้แผ่นกั้นทุกช่องต้องเป็นโลหะต่อลงดินและมี Insulated Bushing", "opts": ["Metal-Clad Switchgear", "Cubicle Switchgear", "Compartmented Switchgear", "Open Frame Switchgear"], "ans": 0},
]
q_part2 = [
    {"unit": "บทที่ 5 บริภัณฑ์ไฟฟ้า (Electrical Equipment)", "q": "9. หม้อแปลงแห้ง Cast Resin จะสั่ง \"ตัดวงจร (Trip)\" เมื่อเซนเซอร์ PTC ตรวจจับอุณหภูมิถึงระดับใด", "opts": ["150 °C", "90 °C", "110 °C", "135 °C"], "ans": 0},
    {"unit": "บทที่ 5 บริภัณฑ์ไฟฟ้า (Electrical Equipment)", "q": "10. การติดตั้งพัดลมระบายความร้อน (AF) ให้หม้อแปลง Cast Resin ช่วยเพิ่มพิกัดการจ่ายโหลดได้เท่าใด", "opts": ["30 – 40 %", "5 – 10 %", "15 – 20 %", "50 – 60 %"], "ans": 0},
    {"unit": "บทที่ 5 บริภัณฑ์ไฟฟ้า (Electrical Equipment)", "q": "11. รหัสมาตรฐาน ANSI No. 50/51 และ ANSI No. 50N/51N หมายถึงรีเลย์ป้องกันชนิดใดตามลำดับ", "opts": ["Overcurrent Relay (กระแสเกิน) และ Ground Fault Relay (กระแสผิดพร่องลงดิน)", "Undervoltage Relay (แรงดันต่ำ) และ Differential Relay (ผลต่างกระแส)", "Directional Overcurrent Relay และ Distance Relay", "Thermal Overload Relay และ Phase Sequence Relay"], "ans": 0},
    {"unit": "บทที่ 5 บริภัณฑ์ไฟฟ้า (Electrical Equipment)", "q": "12. ริงเมนยูนิต (Ring Main Unit : RMU) และสวิตช์ต่อลงดิน (Earthing Switch : ES) มีลักษณะสำคัญอย่างไร", "opts": ["RMU เป็นตู้สวิตช์เกียร์ MV บรรจุก๊าซ SF6 แบบปิดผนึกตลอดอายุการใช้งาน ส่วน ES ใช้ต่อส่วนโลหะที่ปลดไฟแล้วลงดินโดยมี Interlock กับ DS", "RMU ใช้สำหรับระบบแรงดันต่ำ 400 V ส่วน ES ใช้สำหรับตัดกระแสโหลดขณะใช้งานปกติ", "RMU เป็นหม้อแปลงแห้งติดตั้งภายในอาคาร ส่วน ES เป็นกับดักฟ้าผ่าชนิดซิงก์ออกไซด์", "RMU ต้องเติมน้ำมันฉนวนทุกปี ส่วน ES ใช้แทนฟิวส์แรงดันสูง"], "ans": 0},
    {"unit": "บทที่ 5 บริภัณฑ์ไฟฟ้า (Electrical Equipment)", "q": "13. ระดับการป้องกันของตู้ห่อหุ้มหม้อแปลงแห้ง Cast Resin สำหรับการติดตั้ง \"ภายในอาคาร\" และ \"ภายนอกอาคาร\" ต้องใช้มาตรฐานใดตามลำดับ", "opts": ["IP 21 (ภายในอาคาร) และ IP 33 (ภายนอกอาคาร)", "IP 00 (ภายในอาคาร) และ IP 20 (ภายนอกอาคาร)", "IP 44 (ภายในอาคาร) และ IP 68 (ภายนอกอาคาร)", "IP 54 (ภายในอาคาร) และ IP 65 (ภายนอกอาคาร)"], "ans": 0},
    {"unit": "บทที่ 5 บริภัณฑ์ไฟฟ้า (Electrical Equipment)", "q": "14. เหตุใดอาคารสูง โรงพยาบาล หรือห้างสรรพสินค้า จึงนิยมเลือกติดตั้ง \"หม้อแปลงแห้ง Cast Resin\" ภายในอาคารมากกว่าหม้อแปลงน้ำมัน", "opts": ["ใช้ฉนวนแข็งเรซินที่มีจุดติดไฟสูงถึง 350 °C ไม่ติดไฟง่ายและไม่มีน้ำมันรั่วไหลจึงปลอดภัยสูง", "มีราคาถูกกว่าหม้อแปลงน้ำมันและไม่จำเป็นต้องมีระบบป้องกันความร้อน", "สามารถแช่ในน้ำได้โดยตรงและมีขนาดเล็กกว่าหม้อแปลงน้ำมันครึ่งหนึ่ง", "ไม่ต้องใช้พัดลมระบายความร้อนและจ่ายโหลดเกินพิกัดได้ตลอดเวลา"], "ans": 0},
    {"unit": "บทที่ 5 บริภัณฑ์ไฟฟ้า (Electrical Equipment)", "q": "15. แกนหม้อแปลงกระแส (CT) ชนิด Measuring Core แตกต่างจาก Protection Core ในเรื่องค่า Saturation Factor (n) และชั้นความแม่นยำ (Class) อย่างไร", "opts": ["Measuring Core มีค่า n ต่ำ (n < 5 หรือ n < 10) เพื่อให้อิ่มตัวเร็วป้องกันมิเตอร์เสียหาย (Class 0.1–3) ส่วน Protection Core มีค่า n สูง (Class 5P, 10P) เพื่อส่งกระแสลัดวงจรสูงให้รีเลย์ทำงานแม่นยำ", "Measuring Core มีค่า n สูง (Class 5P, 10P) ส่วน Protection Core มีค่า n ต่ำ (Class 0.2, 0.5)", "ทั้งสองแกนมีค่า Saturation Factor เท่ากันแต่ต่างกันที่ขนาดกระแสทุติยภูมิ 1 A กับ 5 A", "Measuring Core ใช้กับระบบแรงดันสูงเท่านั้น ส่วน Protection Core ใช้กับระบบแรงดันต่ำเท่านั้น"], "ans": 0},
]

all_questions = q_part1 + q_part2

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")
tpl_file = os.path.join(cert_dir, "cert_u4_design_30104_2004.html")
out_file = os.path.join(cert_dir, "cert_u5_design_30104_2004.html")
mkdocs_file = os.path.join(base_dir, "mkdocs.yml")

with open(tpl_file, "r", encoding="utf-8") as f:
    tpl_txt = f.read()

q_json = json.dumps(all_questions, ensure_ascii=False)

new_html = tpl_txt.replace(
    "บทที่ 4 : ท่อและทางเดินสาย (Conduit & Raceway)",
    "บทที่ 5 : บริภัณฑ์ไฟฟ้า (Electrical Equipment)",
)
new_html = re.sub(r"const questions = \[.*?\];", lambda m: f"const questions = {q_json};", new_html, count=1, flags=re.DOTALL)

with open(out_file, "w", encoding="utf-8") as f:
    f.write(new_html)

print(f"✅ สร้างไฟล์ข้อสอบบทที่ 5 วิชา 30104-2004 (เวลา 60 นาที / โหลดไวไม่มีใบประกาศ) เรียบร้อย: {out_file} ({os.path.getsize(out_file)} bytes)")

# อัปเดตเมนูใน mkdocs.yml ต่อท้าย '- ใบงานที่ 5: design/ws5.md' (ตรวจจับย่อหน้าอัตโนมัติ)
with open(mkdocs_file, "r", encoding="utf-8") as f:
    yml_lines = f.readlines()

if "cert_u5_design_30104_2004.html" not in "".join(yml_lines):
    new_lines = []
    for line in yml_lines:
        new_lines.append(line)
        if line.strip() == "- ใบงานที่ 5: design/ws5.md":
            indent = " " * (len(line) - len(line.lstrip()))
            new_lines.append(f"{indent}- แบบทดสอบประจำบทที่ 5 (15 ข้อ): apps/certificate/cert_u5_design_30104_2004.html\n")
    with open(mkdocs_file, "w", encoding="utf-8") as f:
        f.writelines(new_lines)
    print("✅ เพิ่มเมนู 'แบบทดสอบประจำบทที่ 5 (15 ข้อ)' ต่อท้าย 'ใบงานที่ 5: design/ws5.md' ใน mkdocs.yml เรียบร้อยแล้ว!")
