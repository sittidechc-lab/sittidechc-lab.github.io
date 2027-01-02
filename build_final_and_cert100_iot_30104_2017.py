import os
import json
import re
import ast

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")
mkdocs_file = os.path.join(base_dir, "mkdocs.yml")

def load_unit_qs(u):
    u_file = os.path.join(cert_dir, f"cert_u{u}_iot_30104_2017.html")
    with open(u_file, "r", encoding="utf-8") as f:
        u_txt = f.read()
    m = re.search(r"const questions = (\[.*?\]);", u_txt, re.DOTALL)
    raw_js = re.sub(r'("\s*:\s*)true\b', r'\1True', m.group(1))
    raw_js = re.sub(r'("\s*:\s*)false\b', r'\1False', raw_js)
    return ast.literal_eval(raw_js)

# 1. สร้างข้อสอบวัดผลปลายภาค บทที่ 8-15 (60 ข้อ / ไม่มีใบประกาศ / เวลา 60 นาที)
final_counts = {8: 8, 9: 8, 10: 8, 11: 8, 12: 7, 13: 7, 14: 7, 15: 7}
final_qs = []
q_num = 1
for u, cnt in final_counts.items():
    for item in load_unit_qs(u)[:cnt]:
        clean_q = re.sub(r"^\d+\.\s*", "", item["q"].strip())
        final_qs.append({
            "unit": "การวัดผลประเมินผลปลายภาค (บทที่ 8 - บทที่ 15)",
            "q": f"{q_num}. {clean_q}",
            "opts": item["opts"],
            "ans": item["ans"],
        })
        q_num += 1

tpl_fast = os.path.join(cert_dir, "cert_u15_iot_30104_2017.html")
out_final = os.path.join(cert_dir, "cert_final_u8_15_iot_30104_2017.html")

with open(tpl_fast, "r", encoding="utf-8") as f:
    fast_txt = f.read()

final_html = (
    fast_txt.replace("แบบทดสอบประจำบท - 30104-2017 อินเทอร์เน็ตของสรรพสิ่ง", "แบบทดสอบวัดผลปลายภาค (60 ข้อ) - 30104-2017 อินเทอร์เน็ตของสรรพสิ่ง")
    .replace("แบบทดสอบออนไลน์ประจำบท (15 ข้อ)", "แบบทดสอบวัดผลปลายภาค (60 ข้อ)")
    .replace("บทที่ 15 : โครงงานบูรณาการเทคโนโลยีอินเทอร์เน็ตของสรรพสิ่ง (IoT Integrated Project)", "การวัดผลประเมินผลปลายภาค (บทที่ 8 - บทที่ 15)")
    .replace("บทที่ 15 โครงงานบูรณาการเทคโนโลยีอินเทอร์เน็ตของสรรพสิ่ง (IoT Integrated Project)", "การวัดผลประเมินผลปลายภาค (บทที่ 8 - บทที่ 15)")
    .replace("เกณฑ์ผ่าน 70% (11/15 ข้อ) | เวลาทำข้อสอบ 20 นาที", "เกณฑ์ผ่าน 70% (42/60 ข้อ) | เวลาทำข้อสอบ 60 นาที")
    .replace("20:00", "60:00")
    .replace("จำนวน 15 ข้อ", "จำนวน 60 ข้อ")
    .replace("ส่งคำตอบและตรวจผลคะแนน (15 ข้อ)", "ส่งคำตอบและตรวจผลคะแนนสอบปลายภาค (60 ข้อ)")
    .replace("20 * 60", "60 * 60")
    .replace("หมดเวลาทำข้อสอบ 20 นาที", "หมดเวลาทำข้อสอบปลายภาค 60 นาที")
    .replace("score >= 11", "score >= 42")
    .replace("(ต้องได้ 11/15 ข้อขึ้นไป)", "(ต้องได้ 42/60 ข้อขึ้นไป)")
)
final_html = re.sub(r"const questions = \[.*?\];", lambda m: f"const questions = {json.dumps(final_qs, ensure_ascii=False)};", final_html, count=1, flags=re.DOTALL)

with open(out_final, "w", encoding="utf-8") as f:
    f.write(final_html)

print(f"✅ 1. สร้างข้อสอบปลายภาค บทที่ 8-15 (60 ข้อ) เรียบร้อย: {out_final} ({len(final_qs)} ข้อ)")

# 2. สร้างข้อสอบวัดผลปลายภาคและรับเกียรติบัตร บทที่ 1-15 (100 ข้อ / มีใบประกาศ / เวลา 90 นาที)
cert_counts = {1: 6, 2: 6, 3: 6, 4: 6, 5: 6, 6: 7, 7: 7, 8: 7, 9: 7, 10: 7, 11: 7, 12: 7, 13: 7, 14: 7, 15: 7}
cert_qs = []
q_num = 1
for u, cnt in cert_counts.items():
    for item in load_unit_qs(u)[:cnt]:
        clean_q = re.sub(r"^\d+\.\s*", "", item["q"].strip())
        cert_qs.append({
            "unit": "การวัดผลประเมินผลปลายภาคและรับเกียรติบัตร (บทที่ 1 - บทที่ 15)",
            "q": f"{q_num}. {clean_q}",
            "opts": item["opts"],
            "ans": item["ans"],
        })
        q_num += 1

tpl_cert100 = os.path.join(cert_dir, "cert_final100_prog_30104_2008.html")
if not os.path.exists(tpl_cert100):
    tpl_cert100 = os.path.join(cert_dir, "cert_prog_30104_2008.html")
out_cert100 = os.path.join(cert_dir, "cert_final100_iot_30104_2017.html")

with open(tpl_cert100, "r", encoding="utf-8") as f:
    c100_txt = f.read()

c100_html = (
    c100_txt.replace("30104-2008 การเขียนโปรแกรมคอมพิวเตอร์ในงานควบคุมไฟฟ้า", "30104-2017 อินเทอร์เน็ตของสรรพสิ่ง")
    .replace("30104-2008", "30104-2017")
    .replace("การเขียนโปรแกรมคอมพิวเตอร์ในงานควบคุมไฟฟ้า", "อินเทอร์เน็ตของสรรพสิ่ง")
    .replace("(2-2-3)", "(1-3-2)")
    .replace("บทที่ 1 - บทที่ 25", "บทที่ 1 - บทที่ 15")
    .replace("บทที่ 1-25", "บทที่ 1-15")
)
c100_html = re.sub(r"const questions = \[.*?\];", lambda m: f"const questions = {json.dumps(cert_qs, ensure_ascii=False)};", c100_html, count=1, flags=re.DOTALL)

with open(out_cert100, "w", encoding="utf-8") as f:
    f.write(c100_html)

print(f"✅ 2. สร้างข้อสอบรับเกียรติบัตร บทที่ 1-15 (100 ข้อ) เรียบร้อย: {out_cert100} ({len(cert_qs)} ข้อ)")

# 3. อัปเดตเมนูใน mkdocs.yml ต่อท้ายบทที่ 15 ในระดับหัวข้อบท
with open(mkdocs_file, "r", encoding="utf-8") as f:
    yml_lines = [l for l in f.readlines() if "cert_final_u8_15_iot_30104_2017.html" not in l and "cert_final100_iot_30104_2017.html" not in l]

in_iot = False
iot_ind = 0
unit_ind = None
new_lines = []

for line in yml_lines:
    s = line.strip()
    ind = len(line) - len(line.lstrip())
    if s.startswith("- ") and "30104-2017" in s and s.endswith(":"):
        in_iot = True
        iot_ind = ind
    elif in_iot and s.startswith("- ") and ind <= iot_ind:
        in_iot = False

    if in_iot and s.startswith("- บทที่ 15"):
        unit_ind = ind

    new_lines.append(line)

    if in_iot and "cert_u15_iot_30104_2017.html" in s:
        u_sp = " " * (unit_ind if unit_ind is not None else ind - 4)
        new_lines.append(f"{u_sp}- 📝 สอบวัดผลปลายภาค บทที่ 8-15 (60 ข้อ): apps/certificate/cert_final_u8_15_iot_30104_2017.html\n")
        new_lines.append(f"{u_sp}- 🎓 สอบวัดผลปลายภาคและรับเกียรติบัตร บทที่ 1-15 (100 ข้อ): apps/certificate/cert_final100_iot_30104_2017.html\n")

with open(mkdocs_file, "w", encoding="utf-8") as f:
    f.writelines(new_lines)

print("✅ 3. เพิ่มเมนูสอบปลายภาค (60 ข้อ) และสอบรับเกียรติบัตร (100 ข้อ) ต่อท้ายบทที่ 15 ใน mkdocs.yml เรียบร้อยแล้ว!")
