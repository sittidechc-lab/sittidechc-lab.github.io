import os
import json
import re
import ast

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")
out_file = os.path.join(cert_dir, "cert_design_30104_2004.html")
mkdocs_file = os.path.join(base_dir, "mkdocs.yml")

def load_unit_qs(u):
    u_file = os.path.join(cert_dir, f"cert_u{u}_design_30104_2004.html")
    with open(u_file, "r", encoding="utf-8") as f:
        u_txt = f.read()
    m = re.search(r"const questions = (\[.*?\]);", u_txt, re.DOTALL)
    raw_js = re.sub(r'("\s*:\s*)true\b', r'\1True', m.group(1))
    raw_js = re.sub(r'("\s*:\s*)false\b', r'\1False', raw_js)
    return ast.literal_eval(raw_js)

# บทที่ 3 จำนวน 8 ข้อ: โจทย์คำนวณหาขนาดสายไฟและเบรกเกอร์ ครอบคลุมทั้งบ้าน 1 เฟส และโรงงาน 3 เฟส
ch3_calc_qs = [
    {"q": "บ้านพักอาศัยระบบ 1 เฟส 230 V วงจรย่อยเครื่องทำน้ำอุ่นขนาด 4,500 W เดินสาย IEC 01 ร้อยท่อเกาะผนัง (กลุ่ม 2) พิกัดกระแสสาย 1.5 ตร.มม.=15.5 A, 2.5 ตร.มม.=21 A, 4 ตร.มม.=28 A ควรเลือกใช้ขนาดเซอร์กิตเบรกเกอร์และสายไฟเท่าใด", "opts": ["CB 20 AT / 1P และสาย IEC 01 ขนาด 2×2.5 ตร.มม. (กระแสโหลด 19.57 A)", "CB 16 AT / 1P และสาย IEC 01 ขนาด 2×1.5 ตร.มม.", "CB 32 AT / 1P และสาย IEC 01 ขนาด 2×6 ตร.มม.", "CB 10 AT / 1P และสาย IEC 01 ขนาด 2×1.5 ตร.มม."], "ans": 0},
    {"q": "บ้านพักอาศัยระบบ 1 เฟส 230 V ติดตั้งเครื่องปรับอากาศ 24,000 BTU กินกระแส 10.5 A ทำงานต่อเนื่อง เดินสาย IEC 01 ในท่อร้อยสาย (กลุ่ม 2) พิกัดสาย 2.5 ตร.มม.=21 A, 4 ตร.มม.=28 A ต้องเลือกเบรกเกอร์และขนาดสายไฟต่ำสุดเท่าใด", "opts": ["CB 16 AT / 1P และสาย IEC 01 ขนาด 2×2.5 ตร.มม. (กระแสออกแบบ 1.25×10.5 = 13.13 A)", "CB 10 AT / 1P และสาย IEC 01 ขนาด 2×1.5 ตร.มม.", "CB 32 AT / 1P และสาย IEC 01 ขนาด 2×6 ตร.มม.", "CB 40 AT / 1P และสาย IEC 01 ขนาด 2×10 ตร.มม."], "ans": 0},
    {"q": "บ้านพักอาศัย 2 ชั้น ใช้มิเตอร์ขนาด 15(45) A ระบบ 1 เฟส 230 V เดินสายประธาน IEC 01 ร้อยท่อในอากาศ (Ca=0.87) พิกัดสาย 10 ตร.มม.=50 A, 16 ตร.มม.=66 A, 25 ตร.มม.=88 A ต้องเลือก Main CB และสายประธานขนาดเท่าใด", "opts": ["Main CB 45 AT (หรือ 50 AT) และสาย IEC 01 ขนาด 2×16 ตร.มม. (It ≥ 50/0.87 = 57.47 A)", "Main CB 45 AT และสาย IEC 01 ขนาด 2×10 ตร.มม.", "Main CB 32 AT และสาย IEC 01 ขนาด 2×6 ตร.มม.", "Main CB 100 AT และสาย IEC 01 ขนาด 2×35 ตร.มม."], "ans": 0},
    {"q": "บ้านพักอาศัยขนาดใหญ่ใช้มิเตอร์ 30(100) A ระบบ 1 เฟส 230 V เดินสายเมนใต้ดินชนิด NYY 2 แกน ฝังดินโดยตรง (Ca=0.90, Cg=0.80) พิกัดสาย NYY ฝังดิน: 35 ตร.มม.=134 A, 50 ตร.มม.=158 A, 70 ตร.มม.=192 A ต้องเลือกสายเมนขนาดเท่าใด (Main CB 100 AT)", "opts": ["สาย NYY ขนาด 2×50 ตร.มม. (It ≥ 100/(0.90×0.80) = 138.89 A)", "สาย NYY ขนาด 2×35 ตร.มม.", "สาย NYY ขนาด 2×25 ตร.มม.", "สาย NYY ขนาด 2×95 ตร.มม."], "ans": 0},
    {"q": "โรงงานอุตสาหกรรมระบบ 3 เฟส 4 สาย 400/230 V วงจรย่อยเครื่องจักรความร้อนทำงานต่อเนื่องโหลด 48 kW (PF = 1.0) เดินสาย IEC 01 ในท่อโลหะ (กลุ่ม 2) พิกัดสาย: 25 ตร.มม.=88 A, 35 ตร.มม.=109 A, 50 ตร.มม.=131 A ต้องเลือก CB 3P และขนาดสายไฟเท่าใด", "opts": ["MCCB 100 AT / 3P และสาย IEC 01 ขนาด 4×35 ตร.มม. (IL = 69.28 A, โหลดต่อเนื่อง = 86.60 A)", "MCCB 63 AT / 3P และสาย IEC 01 ขนาด 4×16 ตร.มม.", "MCCB 80 AT / 3P และสาย IEC 01 ขนาด 4×25 ตร.มม.", "MCCB 160 AT / 3P และสาย IEC 01 ขนาด 4×70 ตร.มม."], "ans": 0},
    {"q": "สายป้อนในโรงงานระบบ 3 เฟส 400 V จ่ายโหลดรวม 85 kVA เดินสาย IEC 01 ในท่อร้อยสายร่วมกัน 2 วงจร (Cg=0.80) ที่อุณหภูมิ 40°C (Ca=0.87) พิกัดสายกลุ่ม 2: 50 ตร.มม.=131 A, 70 ตร.มม.=162 A, 95 ตร.มม.=196 A เลือก MCCB 125 AT ต้องใช้สายขนาดเท่าใด", "opts": ["สาย IEC 01 ขนาด 4×95 ตร.มม. (IL = 122.69 A, It ≥ 125/(0.87×0.80) = 179.60 A)", "สาย IEC 01 ขนาด 4×50 ตร.มม.", "สาย IEC 01 ขนาด 4×70 ตร.มม.", "สาย IEC 01 ขนาด 4×120 ตร.มม."], "ans": 0},
    {"q": "โรงงานแปรรูปอาหารเดินสายป้อนเคเบิล CV (XLPE 1/C) บนรางเคเบิลเปิด (กลุ่ม 6) ระบบ 3 เฟส 400 V โหลดคำนวณ 210 A เลือก MCCB 250 AT (Ca=0.91, Cg=0.85) พิกัดสาย CV กลุ่ม 6: 95 ตร.มม.=298 A, 120 ตร.มม.=346 A, 150 ตร.มม.=395 A ต้องใช้สายขนาดเท่าใด", "opts": ["สาย CV ขนาด 4×120 ตร.มม. (It ≥ 250/(0.91×0.85) = 323.21 A)", "สาย CV ขนาด 4×95 ตร.มม.", "สาย CV ขนาด 4×70 ตร.มม.", "สาย CV ขนาด 4×185 ตร.มม."], "ans": 0},
    {"q": "วงจรสายป้อนหลักของอาคารโรงงานระบบ 3 เฟส 400 V กระแสโหลดสูงสุด 420 A เลือก Main ACB 500 AT เดินสาย CV ควบ 2 ชุดในท่อฝังดิน (Ca=0.90, Cg=0.80) พิกัดสาย CV ฝังดิน: 185 ตร.มม.=335 A, 240 ตร.มม.=385 A ต้องใช้สายขนาดเท่าใด", "opts": ["เดินสายควบ 2×(4×240 ตร.มม.) (It ต่อชุด ≥ 250/(0.90×0.80) = 347.22 A)", "เดินสายควบ 2×(4×185 ตร.มม.)", "เดินสายควบ 2×(4×150 ตร.มม.)", "เดินสายเดี่ยว 4×300 ตร.มม."], "ans": 0},
]

# บทที่ 7 เพิ่มเติมอีก 1 ข้อ (รวมกับ 15 ข้อเดิมของบทที่ 7 เป็น 16 ข้อ)
ch7_extra_q = {
    "q": "วงจรย่อยแสงสว่างในโรงงานอุตสาหกรรมระบบ 1 เฟส 230 V ใช้โคมไฟ LED โรงงานขนาด 150 W (PF = 0.90) จำนวน 16 โคม ทำงานต่อเนื่องเกิน 3 ชั่วโมง ควรเลือกใช้เซอร์กิตเบรกเกอร์ขนาดมาตรฐานเท่าใด",
    "opts": ["CB 16 AT หรือ 20 AT / 1P (กระแสจริง 11.59 A, คิดโหลดต่อเนื่อง 1.25×11.59 = 14.49 A)", "CB 10 AT / 1P", "CB 32 AT / 1P", "CB 6 AT / 1P"],
    "ans": 0,
}

# จัดสัดส่วน 60 ข้อตามที่กำหนด: บท 1=3, บท 2=3, บท 3=8(คำนวณ), บท 4=5, บท 5=5, บท 6=5, บท 7=16, บท 8=5, บท 9=5, บท 10=5
selected = []
for item in load_unit_qs(1)[:3]: selected.append(item)
for item in load_unit_qs(2)[:3]: selected.append(item)
for item in ch3_calc_qs: selected.append(item)
for item in load_unit_qs(4)[:5]: selected.append(item)
for item in load_unit_qs(5)[:5]: selected.append(item)
for item in load_unit_qs(6)[:5]: selected.append(item)
for item in load_unit_qs(7)[:15]: selected.append(item)
selected.append(ch7_extra_q)
for item in load_unit_qs(8)[:5]: selected.append(item)
for item in load_unit_qs(9)[:5]: selected.append(item)
for item in load_unit_qs(10)[:5]: selected.append(item)

cert_questions = []
for idx, item in enumerate(selected, start=1):
    clean_q = re.sub(r"^\d+\.\s*", "", item["q"].strip())
    cert_questions.append({
        "unit": "การวัดผลประเมินผลออนไลน์ (บทที่ 1 - บทที่ 10)",
        "q": f"{idx}. {clean_q}",
        "opts": item["opts"],
        "ans": item["ans"],
    })

with open(out_file, "r", encoding="utf-8") as f:
    html_txt = f.read()

q_json = json.dumps(cert_questions, ensure_ascii=False)

new_html = html_txt
new_html = new_html.replace("เครื่องทำความเย็นและปรับอากาศ", "การออกแบบระบบไฟฟ้า")
new_html = new_html.replace("100 ข้อ", "60 ข้อ").replace("50 ข้อ", "60 ข้อ")
new_html = new_html.replace("70/100", "42/60").replace("70 / 100", "42 / 60")
new_html = new_html.replace("35/50", "42/60").replace("35 / 50", "42 / 60")
new_html = new_html.replace("score >= 70", "score >= 42").replace("score >= 35", "score >= 42")
new_html = new_html.replace("120:00", "90:00").replace("120 * 60", "90 * 60")
new_html = re.sub(r"เวลาทำข้อสอบ\s*2\s*ชั่วโมง\s*\(120\s*นาที\)", "เวลาทำข้อสอบ 1 ชั่วโมง 30 นาที (90 นาที)", new_html)
new_html = re.sub(r"const questions = \[.*?\];", lambda m: f"const questions = {q_json};", new_html, count=1, flags=re.DOTALL)

with open(out_file, "w", encoding="utf-8") as f:
    f.write(new_html)

print(f"✅ อัปเดตข้อสอบเกียรติบัตร วิชา 30104-2004 เป็น 60 ข้อ (เกณฑ์ผ่าน 42/60, เวลา 90 นาที) เรียบร้อย: {out_file} ({len(cert_questions)} ข้อ / {os.path.getsize(out_file)} bytes)")

# อัปเดตชื่อเมนูใน mkdocs.yml ให้แสดง (60 ข้อ) ตรงกัน
with open(mkdocs_file, "r", encoding="utf-8") as f:
    yml_txt = f.read()

yml_txt = yml_txt.replace(
    "สอบวัดผลออนไลน์และรับเกียรติบัตร (100 ข้อ): apps/certificate/cert_design_30104_2004.html",
    "สอบวัดผลออนไลน์และรับเกียรติบัตร (60 ข้อ): apps/certificate/cert_design_30104_2004.html",
)
with open(mkdocs_file, "w", encoding="utf-8") as f:
    f.write(yml_txt)

print("✅ อัปเดตชื่อเมนูใน mkdocs.yml เป็น '🎓 สอบวัดผลออนไลน์และรับเกียรติบัตร (60 ข้อ)' เรียบร้อยแล้ว!")
