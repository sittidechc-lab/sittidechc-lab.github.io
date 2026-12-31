import os
import json
import re
import ast

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")
out_file = os.path.join(cert_dir, "cert_final_u6_10_design_30104_2004.html")
mkdocs_file = os.path.join(base_dir, "mkdocs.yml")

# ดึงข้อสอบจากบทที่ 6-10 บทละ 12 ข้อ รวม 60 ข้อ เรียงเลขข้อ 1-60 โดยไม่ระบุบท
final_questions = []
q_num = 1

for u in range(6, 11):
    u_file = os.path.join(cert_dir, f"cert_u{u}_design_30104_2004.html")
    with open(u_file, "r", encoding="utf-8") as f:
        u_txt = f.read()

    m = re.search(r"const questions = (\[.*?\]);", u_txt, re.DOTALL)
    raw_js = re.sub(r'("\s*:\s*)true\b', r'\1True', m.group(1))
    raw_js = re.sub(r'("\s*:\s*)false\b', r'\1False', raw_js)
    u_qs = ast.literal_eval(raw_js)[:12]

    for item in u_qs:
        clean_q = re.sub(r"^\d+\.\s*", "", item["q"].strip())
        final_questions.append({
            "unit": "การวัดผลประเมินผลปลายภาค (บทที่ 6 - บทที่ 10)",
            "q": f"{q_num}. {clean_q}",
            "opts": item["opts"],
            "ans": item["ans"],
        })
        q_num += 1

tpl_file = os.path.join(cert_dir, "cert_u10_design_30104_2004.html")
with open(tpl_file, "r", encoding="utf-8") as f:
    tpl_txt = f.read()

q_json = json.dumps(final_questions, ensure_ascii=False)

new_html = (
    tpl_txt.replace("แบบทดสอบประจำบท - 30104-2004 การออกแบบระบบไฟฟ้า", "แบบทดสอบวัดผลปลายภาค (60 ข้อ) - 30104-2004 การออกแบบระบบไฟฟ้า")
    .replace("แบบทดสอบออนไลน์ประจำบท (15 ข้อ)", "แบบทดสอบวัดผลปลายภาค (60 ข้อ)")
    .replace("บทที่ 10 : การออกแบบวงจรประธาน (Service Circuit Design)", "การวัดผลประเมินผลปลายภาค (บทที่ 6 - บทที่ 10)")
    .replace("เกณฑ์ผ่าน 70% (11/15 ข้อ) | เวลาทำข้อสอบ 60 นาที", "เกณฑ์ผ่าน 70% (42/60 ข้อ) | เวลาทำข้อสอบ 90 นาที (1 ชั่วโมง 30 นาที)")
    .replace("60:00", "90:00")
    .replace("จำนวน 15 ข้อ", "จำนวน 60 ข้อ")
    .replace("ส่งคำตอบและตรวจผลคะแนน (15 ข้อ)", "ส่งคำตอบและตรวจผลคะแนนสอบปลายภาค (60 ข้อ)")
    .replace("60 * 60", "90 * 60")
    .replace("หมดเวลาทำข้อสอบ 60 นาที", "หมดเวลาทำข้อสอบปลายภาค 90 นาที")
    .replace("score >= 11", "score >= 42")
    .replace("(ต้องได้ 11/15 ข้อขึ้นไป)", "(ต้องได้ 42/60 ข้อขึ้นไป)")
)

new_html = re.sub(r"const questions = \[.*?\];", lambda m: f"const questions = {q_json};", new_html, count=1, flags=re.DOTALL)

with open(out_file, "w", encoding="utf-8") as f:
    f.write(new_html)

print(f"✅ สร้างไฟล์ข้อสอบปลายภาค วิชา 30104-2004 (60 ข้อ / 90 นาที / โหลดไวไม่มีใบประกาศ) เรียบร้อย: {out_file} ({len(final_questions)} ข้อ / {os.path.getsize(out_file)} bytes)")

# แทรกเมนูใน mkdocs.yml ต่อท้ายสุดหลังบทที่ 10 ในระดับหัวข้อบท
with open(mkdocs_file, "r", encoding="utf-8") as f:
    yml_lines = [l for l in f.readlines() if "cert_final_u6_10_design_30104_2004.html" not in l]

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
    new_line = f"{final_ind}- 📝 สอบวัดผลปลายภาค บทที่ 6-10 (60 ข้อ): apps/certificate/cert_final_u6_10_design_30104_2004.html\n"
    yml_lines.insert(insert_idx, new_line)
    with open(mkdocs_file, "w", encoding="utf-8") as f:
        f.writelines(yml_lines)
    print("✅ แทรกเมนู '📝 สอบวัดผลปลายภาค บทที่ 6-10 (60 ข้อ)' ต่อท้ายสุดหลังบทที่ 10 ในระดับหัวข้อบทเรียบร้อยแล้ว!")
