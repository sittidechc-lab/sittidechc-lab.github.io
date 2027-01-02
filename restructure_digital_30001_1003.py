import os
import re

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
dig_dir = os.path.join(base_dir, "docs", "digital")
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")
mkdocs_file = os.path.join(base_dir, "mkdocs.yml")

os.makedirs(dig_dir, exist_ok=True)

with open(mkdocs_file, "r", encoding="utf-8") as f:
    yml_lines = f.readlines()

s = next((i for i, l in enumerate(yml_lines) if "30001-1003" in l), None)
if s is None:
    print("❌ ไม่พบหมวด 30001-1003 ใน mkdocs.yml")
    raise SystemExit

c_ind = len(yml_lines[s]) - len(yml_lines[s].lstrip())
e = next((i for i in range(s + 1, len(yml_lines)) if yml_lines[i].lstrip().startswith("- ") and (len(yml_lines[i]) - len(yml_lines[i].lstrip())) <= c_ind), len(yml_lines))

# ดึงชื่อบทที่ 1-15 เดิมของ 30001-1003
chapters = []
for i in range(s + 1, e):
    m = re.match(r"^\s*-\s*(บทที่\s+(\d+)\s+[^:]+):\s*$", yml_lines[i])
    if m:
        chapters.append((int(m.group(2)), m.group(1).strip()))

# สร้างไฟล์ v1.md - v15.md ใน docs/digital/ รอฝังวิดีโอ
for u, title in chapters:
    vpath = os.path.join(dig_dir, f"v{u}.md")
    if not os.path.exists(vpath):
        with open(vpath, "w", encoding="utf-8") as f:
            f.write(f"# วิดีโอประกอบการเรียนรู้ {title}\n\nรายวิชา 30001-1003 การประยุกต์ใช้เทคโนโลยีดิจิทัลในอาชีพ ระดับชั้น ปวส.\n\n*กำลังอัปโหลดวิดีโอประกอบการเรียนรู้...*\n")

sp0 = " " * c_ind
sp1 = " " * (c_ind + 4)
sp2 = " " * (c_ind + 8)

new_block = [
    f"{sp0}- 11. การประยุกต์ใช้เทคโนโลยีดิจิทัลในอาชีพ (30001-1003):\n",
    f"{sp1}- เอกสารผู้สอนและแผนการสอน:\n",
    f"{sp2}- โครงการจัดการเรียนรู้ (Course Syllabus): digital/plan.md\n",
    f"{sp2}- แบบวิเคราะห์หลักสูตรรายวิชา: digital/analysis.md\n",
    f"{sp2}- แผนการจัดการเรียนรู้รายหน่วย (บทที่ 1-15): digital/units.md\n",
]

for u, title in chapters:
    new_block.extend([
        f"{sp1}- {title}:\n",
        f"{sp2}- ใบความรู้ บทที่ {u}: digital/ch{u}.md\n",
        f"{sp2}- ใบงานที่ {u}: digital/ws{u}.md\n",
        f"{sp2}- วิดีโอประกอบการเรียนรู้ บทที่ {u}: digital/v{u}.md\n",
    ])
    if u == 8 and os.path.exists(os.path.join(cert_dir, "cert_midterm_digital_30001_1003.html")):
        new_block.append(f"{sp1}- 📝 สอบวัดผลกลางภาค บทที่ 1-8 (50 ข้อ): apps/certificate/cert_midterm_digital_30001_1003.html\n")

if os.path.exists(os.path.join(cert_dir, "cert_digital_30001_1003.html")):
    new_block.append(f"{sp1}- 🎓 สอบวัดผลออนไลน์และรับเกียรติบัตร (50 ข้อ): apps/certificate/cert_digital_30001_1003.html\n")

final_lines = yml_lines[:s] + new_block + yml_lines[e:]
with open(mkdocs_file, "w", encoding="utf-8") as f:
    f.writelines(final_lines)

print(f"✅ ปรับโครงสร้างวิชา 11. การประยุกต์ใช้เทคโนโลยีดิจิทัลในอาชีพ (30001-1003) เหมือนวิชา 30104-2017 เรียบร้อย ({len(chapters)} บท)!")
