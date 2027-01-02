import os
import re
import json
import ast
import random

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
cert_dir = os.path.join(base_dir, "docs", "apps", "certificate")

random.seed(25700102)
shuffled_files = 0

for u in range(1, 15):
    p = os.path.join(cert_dir, f"cert_u{u}_prog_30104_2008.html")
    if not os.path.exists(p):
        continue

    with open(p, "r", encoding="utf-8") as f:
        h = f.read()

    m = re.search(r"const questions = (\[.*?\]);", h, re.DOTALL)
    if not m:
        continue

    raw_js = re.sub(r'("\s*:\s*)true\b', r'\1True', m.group(1))
    raw_js = re.sub(r'("\s*:\s*)false\b', r'\1False', raw_js)
    qs = ast.literal_eval(raw_js)

    # สุ่มลำดับข้อสอบทั้ง 15 ข้อใหม่
    random.shuffle(qs)

    new_qs = []
    for idx, item in enumerate(qs, start=1):
        clean_q = re.sub(r"^\d+\.\s*", "", item["q"].strip())
        opts = list(item["opts"])
        correct_text = opts[item["ans"]]

        # สุ่มสลับตัวเลือกทั้ง 4 ตัวเลือกใหม่
        random.shuffle(opts)
        new_ans = opts.index(correct_text)

        new_item = dict(item)
        new_item["q"] = f"{idx}. {clean_q}"
        new_item["opts"] = opts
        new_item["ans"] = new_ans
        new_qs.append(new_item)

    q_json = json.dumps(new_qs, ensure_ascii=False)
    new_h = re.sub(r"const questions = \[.*?\];", lambda x: f"const questions = {q_json};", h, count=1, flags=re.DOTALL)

    with open(p, "w", encoding="utf-8") as f:
        f.write(new_h)

    shuffled_files += 1
    print(f"✅ สุ่มข้อ + สุ่มตัวเลือกใหม่เรียบร้อย: cert_u{u}_prog_30104_2008.html ({len(new_qs)} ข้อ)")

print(f"\n🔀 สุ่มลำดับข้อและตัวเลือกใหม่ วิชา 30104-2008 สำเร็จทั้งหมด: {shuffled_files} ไฟล์")
