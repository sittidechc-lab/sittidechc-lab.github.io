import os
import json
import re
import ast

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")
out_file = os.path.join(cert_dir, "cert_design_30104_2004.html")
mkdocs_file = os.path.join(base_dir, "mkdocs.yml")

# ดึงข้อสอบจากบทที่ 1-10 บทละ 10 ข้อ รวม 100 ข้อ เรียงเลขข้อ 1-100 โดยไม่ระบุบท
cert_questions = []
q_num = 1

for u in range(1, 11):
    u_file = os.path.join(cert_dir, f"cert_u{u}_design_30104_2004.html")
    with open(u_file, "r", encoding="utf-8") as f:
        u_txt = f.read()

    m = re.search(r"const questions = (\[.*?\]);", u_txt, re.DOTALL)
    raw_js = re.sub(r'("\s*:\s*)true\b', r'\1True', m.group(1))
    raw_js = re.sub(r'("\s*:\s*)false\b', r'\1False', raw_js)
    u_qs = ast.literal_eval(raw_js)[:10]

    for item in u_qs:
        clean_q = re.sub(r"^\d+\.\s*", "", item["q"].strip())
        cert_questions.append({
            "unit": "การวัดผลประเมินผลออนไลน์ (บทที่ 1 - บทที่ 10)",
            "q": f"{q_num}. {clean_q}",
            "opts": item["opts"],
            "ans": item["ans"],
        })
        q_num += 1

# ค้นหาไฟล์แม่แบบเกียรติบัตรที่มีโลโก้คู่ + ลายเซ็นคุณครู
tpl_candidates = [
    "cert_digital_20001_1005.html",
    "cert_refrig_30104_0005.html",
    "cert_motor_30104_2002.html",
    "cert_plc_30104_2003.html",
]
tpl_file = None
for cand in tpl_candidates:
    p = os.path.join(cert_dir, cand)
    if os.path.exists(p):
        tpl_file = p
        break

if tpl_file is None:
    for fn in sorted(os.listdir(cert_dir)):
        if fn.startswith("cert_") and "_u" not in fn and "midterm" not in fn and "final" not in fn and fn.endswith(".html"):
            tpl_file = os.path.join(cert_dir, fn)
            break

with open(tpl_file, "r", encoding="utf-8") as f:
    tpl_txt = f.read()

q_json = json.dumps(cert_questions, ensure_ascii=False)

new_html = tpl_txt
# แทนที่ชื่อวิชาเดิมในแม่แบบให้เป็น 30104-2004 การออกแบบระบบไฟฟ้า
old_courses = [
    "20001-1005 การใช้เทคโนโลยีดิจิทัลเพื่ออาชีพ",
    "การใช้เทคโนโลยีดิจิทัลเพื่ออาชีพ (20001-1005)",
    "30104-0005 เครื่องทำความเย็นและปรับอากาศ",
    "เครื่องทำความเย็นและปรับอากาศ (30104-0005)",
    "30104-2002 การควบคุมมอเตอร์ไฟฟ้า",
    "การควบคุมมอเตอร์ไฟฟ้า (30104-2002)",
    "30104-2003 การโปรแกรมและควบคุมไฟฟ้า",
]
for oc in old_courses:
    new_html = new_html.replace(oc, "30104-2004 การออกแบบระบบไฟฟ้า")

new_html = re.sub(r"\b30104-\d{4}\b|\b20001-\d{4}\b", "30104-2004", new_html)
new_html = re.sub(r"const questions = \[.*?\];", lambda m: f"const questions = {q_json};", new_html, count=1, flags=re.DOTALL)

# ตั้งเวลาสอบ 120 นาที (2 ชั่วโมง) และเกณฑ์ผ่าน 70 คะแนน
new_html = new_html.replace("90:00", "120:00").replace("60:00", "120:00")
new_html = new_html.replace("90 * 60", "120 * 60").replace("60 * 60", "120 * 60")
new_html = new_html.replace("เวลาทำข้อสอบ 1 ชั่วโมง 30 นาที (90 นาที)", "เวลาทำข้อสอบ 2 ชั่วโมง (120 นาที)")
new_html = new_html.replace("เวลาทำข้อสอบ 90 นาที", "เวลาทำข้อสอบ 2 ชั่วโมง (120 นาที)")
new_html = new_html.replace("เวลาทำข้อสอบ 60 นาที", "เวลาทำข้อสอบ 2 ชั่วโมง (120 นาที)")
new_html = new_html.replace("score >= 42", "score >= 70").replace("42/60", "70/100")

with open(out_file, "w", encoding="utf-8") as f:
    f.write(new_html)

print(f"✅ สร้างไฟล์ข้อสอบเกียรติบัตร 100 ข้อ วิชา 30104-2004 (เวลา 2 ชั่วโมง / โลโก้คู่ + ลายเซ็นครู) เรียบร้อย: {out_file} ({len(cert_questions)} ข้อ / {os.path.getsize(out_file)} bytes)")

# แทรกเมนูต่อท้ายสุดของรายวิชา 30104-2004 ใน mkdocs.yml
with open(mkdocs_file, "r", encoding="utf-8") as f:
    yml_lines = [l for l in f.readlines() if "cert_design_30104_2004.html" not in l]

in_course = False
course_ind = 0
unit_ind = None
insert_idx = None

for idx, line in enumerate(yml_lines):
    s = line.strip()
    ind = len(line) - len(line.lstrip())
    if s.startswith("- ") and "30104-2004" in s and s.endswith(":"):
        in_course = True
        course_ind = ind
    elif in_course:
        if s.startswith("- บทที่ ") and unit_ind is None:
            unit_ind = ind
        if s.startswith("- ") and ind <= course_ind:
            insert_idx = idx
            in_course = False
            break

if in_course and insert_idx is None:
    insert_idx = len(yml_lines)

if insert_idx is not None:
    final_ind = " " * (unit_ind if unit_ind is not None else course_ind + 4)
    new_line = f"{final_ind}- 🎓 สอบวัดผลออนไลน์และรับเกียรติบัตร (100 ข้อ): apps/certificate/cert_design_30104_2004.html\n"
    yml_lines.insert(insert_idx, new_line)
    with open(mkdocs_file, "w", encoding="utf-8") as f:
        f.writelines(yml_lines)
    print("✅ แทรกเมนู '🎓 สอบวัดผลออนไลน์และรับเกียรติบัตร (100 ข้อ)' ต่อท้ายสุดของรายวิชา 30104-2004 เรียบร้อยแล้ว!")
