import os

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
index_file = os.path.join(base_dir, "docs", "index.md")

with open(index_file, "r", encoding="utf-8") as f:
    lines = [l for l in f.readlines() if "30001-1001" not in l]

ent_card = """
-   💼 **การเป็นผู้ประกอบการ (30001-1001)**

    ---

    รวมเอกสารทฤษฎีและใบงานการสร้างแนวคิดธุรกิจ วิเคราะห์ SWOT การตลาด การคำนวณต้นทุน-จุดคุ้มทุน และการเขียนแผนธุรกิจ

    [➔ เข้าสู่บทเรียนและใบงาน](entrepreneurship/ch1.md)
"""

new_lines = []
inserted = False
for line in lines:
    new_lines.append(line)
    if "[➔ เข้าสู่บทเรียนและใบงาน](project/index.md)" in line and not inserted:
        new_lines.append(ent_card)
        inserted = True

with open(index_file, "w", encoding="utf-8") as f:
    f.writelines(new_lines)

print("✅ ซ่อมการ์ด 30104-0002 และวางการ์ด '💼 การเป็นผู้ประกอบการ (30001-1001)' ต่อท้ายการ์ดที่ 13 เรียบร้อยสมบูรณ์!")
