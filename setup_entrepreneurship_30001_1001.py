import os

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
ent_dir = os.path.join(base_dir, "docs", "entrepreneurship")
mkdocs_file = os.path.join(base_dir, "mkdocs.yml")

os.makedirs(ent_dir, exist_ok=True)

chapters = [
    (1, "บทที่ 1 ความรู้เบื้องต้นเกี่ยวกับการเป็นผู้ประกอบการ (Introduction to Entrepreneurship)"),
    (2, "บทที่ 2 คุณสมบัติและจรรยาบรรณของผู้ประกอบการ (Traits & Business Ethics)"),
    (3, "บทที่ 3 การจัดตั้งธุรกิจและรูปแบบองค์กรธุรกิจ (Business Establishment & Organization)"),
    (4, "บทที่ 4 การสำรวจโอกาสทางธุรกิจและการวิเคราะห์สภาพแวดล้อม (SWOT Analysis)"),
    (5, "บทที่ 5 การบริหารจัดการและทรัพยากรมนุษย์ (Business Management & HR)"),
    (6, "บทที่ 6 การจัดการการผลิตและการดำเนินงาน (Production & Operations Management)"),
    (7, "บทที่ 7 การตลาดและการวิเคราะห์พฤติกรรมผู้บริโภค (Marketing & Consumer Behavior)"),
    (8, "บทที่ 8 การใช้เทคโนโลยีดิจิทัลในการประกอบธุรกิจ (Digital Business & E-Commerce)"),
    (9, "บทที่ 9 การจัดหาเงินทุนและการวางแผนการเงินเบื้องต้น (Funding & Financial Planning)"),
    (10, "บทที่ 10 การคำนวณต้นทุน การตั้งราคา และจุดคุ้มทุน (Cost, Pricing & Break-Even Point)"),
    (11, "บทที่ 11 โครงสร้างและหลักการเขียนแผนธุรกิจ (Business Plan Structure)"),
    (12, "บทที่ 12 การเขียนแผนการตลาดและแผนการผลิต/ดำเนินงาน (Marketing & Operation Plan)"),
    (13, "บทที่ 13 การเขียนแผนการเงินและแผนบริหารความเสี่ยง (Financial & Risk Management Plan)"),
    (14, "บทที่ 14 การบูรณาการแผนธุรกิจอย่างง่ายด้วยเทคโนโลยีดิจิทัล (Business Plan Integration)"),
    (15, "บทที่ 15 การนำเสนอแผนธุรกิจและประเมินผล (Business Plan Pitching & Evaluation)"),
]

doc_pages = {
    "plan.md": "โครงการสอนรายวิชา (Course Syllabus) 30001-1001 การเป็นผู้ประกอบการ",
    "analysis.md": "แบบวิเคราะห์หลักสูตรรายวิชา 30001-1001 การเป็นผู้ประกอบการ",
    "units.md": "แผนการจัดการเรียนรู้รายหน่วย (บทที่ 1-15) 30001-1001 การเป็นผู้ประกอบการ",
}

for fname, title in doc_pages.items():
    fpath = os.path.join(ent_dir, fname)
    if not os.path.exists(fpath):
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(f"<h1>{title}</h1>\n<p>รายวิชา 30001-1001 การเป็นผู้ประกอบการ (Entrepreneurship) หน่วยกิต 2-2-3 ระดับชั้น ปวส.</p>\n<p><em>กำลังอัปโหลดเอกสาร PDF...</em></p>\n")

for u, title in chapters:
    for prefix, label in [("ch", f"ใบความรู้ บทที่ {u}"), ("ws", f"ใบงานที่ {u}")]:
        fpath = os.path.join(ent_dir, f"{prefix}{u}.md")
        if not os.path.exists(fpath):
            with open(fpath, "w", encoding="utf-8") as f:
                f.write(f"<h1>{title}</h1>\n<p><strong>{label}</strong> | รายวิชา 30001-1001 การเป็นผู้ประกอบการ (2-2-3)</p>\n<p><em>กำลังอัปโหลดเอกสาร PDF...</em></p>\n")
    vpath = os.path.join(ent_dir, f"v{u}.md")
    if not os.path.exists(vpath):
        with open(vpath, "w", encoding="utf-8") as f:
            f.write(f"# วิดีโอประกอบการเรียนรู้ {title}\n\nรายวิชา 30001-1001 การเป็นผู้ประกอบการ (2-2-3) ระดับชั้น ปวส.\n\n*กำลังอัปโหลดวิดีโอประกอบการเรียนรู้...*\n")

with open(mkdocs_file, "r", encoding="utf-8") as f:
    yml_lines = f.readlines()

if "30001-1001" not in "".join(yml_lines):
    s = next(i for i, l in enumerate(yml_lines) if "30104-2017" in l)
    c_ind = len(yml_lines[s]) - len(yml_lines[s].lstrip())
    e = next((i for i in range(s + 1, len(yml_lines)) if yml_lines[i].lstrip().startswith("- ") and (len(yml_lines[i]) - len(yml_lines[i].lstrip())) <= c_ind), len(yml_lines))

    sp0 = " " * c_ind
    sp1 = " " * (c_ind + 4)
    sp2 = " " * (c_ind + 8)

    block = [
        f"{sp0}- 6. การเป็นผู้ประกอบการ (30001-1001):\n",
        f"{sp1}- เอกสารผู้สอนและแผนการสอน:\n",
        f"{sp2}- โครงการสอน (Course Syllabus): entrepreneurship/plan.md\n",
        f"{sp2}- แบบวิเคราะห์หลักสูตรรายวิชา: entrepreneurship/analysis.md\n",
        f"{sp2}- แผนการจัดการเรียนรู้รายหน่วย (บทที่ 1-15): entrepreneurship/units.md\n",
    ]
    for u, title in chapters:
        block.extend([
            f"{sp1}- {title}:\n",
            f"{sp2}- ใบความรู้ บทที่ {u}: entrepreneurship/ch{u}.md\n",
            f"{sp2}- ใบงานที่ {u}: entrepreneurship/ws{u}.md\n",
            f"{sp2}- วิดีโอประกอบการเรียนรู้ บทที่ {u}: entrepreneurship/v{u}.md\n",
        ])

    new_lines = yml_lines[:e] + block + yml_lines[e:]
    with open(mkdocs_file, "w", encoding="utf-8") as f:
        f.writelines(new_lines)
    print("✅ สร้างโฟลเดอร์ docs/entrepreneurship/ (48 ไฟล์) และเพิ่มสารบัญวิชา 30001-1001 ใน mkdocs.yml เรียบร้อยแล้ว!")
else:
    print("ℹ️ มีรายวิชา 30001-1001 อยู่ใน mkdocs.yml แล้ว")
