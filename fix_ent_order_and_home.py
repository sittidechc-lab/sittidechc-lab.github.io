import os
import re

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
mkdocs_file = os.path.join(base_dir, "mkdocs.yml")
index_file = os.path.join(base_dir, "docs", "index.md")

# 1. ย้าย 30001-1001 ไปต่อท้าย 13. โครงงานด้านไฟฟ้า (30104-2070) และตั้งเลขเป็น 14.
with open(mkdocs_file, "r", encoding="utf-8") as f:
    yml_lines = f.readlines()

s_ent = next((i for i, l in enumerate(yml_lines) if "30001-1001" in l), None)
if s_ent is not None:
    ind_ent = len(yml_lines[s_ent]) - len(yml_lines[s_ent].lstrip())
    e_ent = next((i for i in range(s_ent + 1, len(yml_lines)) if yml_lines[i].lstrip().startswith("- ") and (len(yml_lines[i]) - len(yml_lines[i].lstrip())) <= ind_ent), len(yml_lines))
    ent_block = yml_lines[s_ent:e_ent]
    ent_block[0] = re.sub(r"^(\s*-\s*)\d+\.", r"\g<1>14.", ent_block[0])

    rem_lines = yml_lines[:s_ent] + yml_lines[e_ent:]
    s_proj = next((i for i, l in enumerate(rem_lines) if "30104-2070" in l), None)
    if s_proj is not None:
        ind_proj = len(rem_lines[s_proj]) - len(rem_lines[s_proj].lstrip())
        e_proj = next((i for i in range(s_proj + 1, len(rem_lines)) if rem_lines[i].lstrip().startswith("- ") and (len(rem_lines[i]) - len(rem_lines[i].lstrip())) <= ind_proj), len(rem_lines))
        final_yml = rem_lines[:e_proj] + ent_block + rem_lines[e_proj:]
        with open(mkdocs_file, "w", encoding="utf-8") as f:
            f.writelines(final_yml)
        print("✅ ย้ายหมวดวิชาไปต่อท้ายข้อ 13 และตั้งชื่อเป็น '14. การเป็นผู้ประกอบการ (30001-1001)' ใน mkdocs.yml เรียบร้อย!")

# 2. เพิ่มรายการ '💼 การเป็นผู้ประกอบการ (30001-1001)' ลงในหน้าแรก docs/index.md
with open(index_file, "r", encoding="utf-8") as f:
    idx_lines = [l for l in f.readlines() if "30001-1001" not in l]

new_idx = []
inserted = False
for line in idx_lines:
    new_idx.append(line)
    if "30104-0002" in line and not inserted:
        new_idx.append("- 💼 **การเป็นผู้ประกอบการ (30001-1001)** รวมเอกสารทฤษฎีและใบงานการสร้างแนวคิดธุรกิจ วิเคราะห์ SWOT การตลาด การคำนวณต้นทุน-จุดคุ้มทุน และการเขียนแผนธุรกิจ [➔ เข้าสู่บทเรียนและใบงาน](entrepreneurship/plan.md)\n")
        inserted = True

with open(index_file, "w", encoding="utf-8") as f:
    f.writelines(new_idx)

print("✅ เพิ่มการ์ดรายวิชา '💼 การเป็นผู้ประกอบการ (30001-1001)' บนหน้าแรก docs/index.md เรียบร้อย!")
