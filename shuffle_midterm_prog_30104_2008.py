import os
import re
import json
import ast
import random

base_dir = r"C:\Users\Acer\Documents\GitHub\kru-sittidej.github.io"
target_file = os.path.join(base_dir, "docs", "apps", "certificate", "cert_midterm_u1_7_prog_30104_2008.html")

random.seed(2570010299)

with open(target_file, "r", encoding="utf-8") as f:
    h = f.read()

m = re.search(r"const questions = (\[.*?\]);", h, re.DOTALL)
raw_js = re.sub(r'("\s*:\s*)true\b', r'\1True', m.group(1))
raw_js = re.sub(r'("\s*:\s*)false\b', r'\1False', raw_js)
qs = ast.literal_eval(raw_js)

# สุ่มสลับลำดับข้อสอบทั้งหมดใหม่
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

with open(target_file, "w", encoding="utf-8") as f:
    f.write(new_h)

print(f"🔀 สุ่มลำดับข้อและตัวเลือกใหม่เรียบร้อย: cert_midterm_u1_7_prog_30104_2008.html (ทั้งหมด {len(new_qs)} ข้อ)")
