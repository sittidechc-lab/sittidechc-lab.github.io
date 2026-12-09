site_name: คลังสื่อการสอนและผลงาน - ครูสิทธิเดช ไชยทองพันธ์
theme:
  name: material
  language: th
  font:
    text: Prompt
    code: JetBrains Mono
  logo: assets/profile.jpg
  favicon: assets/profile.jpg
  palette:
    - scheme: default
      primary: teal
      accent: amber
      toggle:
        icon: material/brightness-7
        name: สลับเป็นโหมดมืด
    - scheme: slate
      primary: teal
      accent: amber
      toggle:
        icon: material/brightness-4
        name: สลับเป็นโหมดสว่าง

markdown_extensions:
  - attr_list
  - md_in_html
  - pymdownx.superfences

extra_css:
  - stylesheets/extra.css

nav:
  - หน้าแรก: index.md
  - รายวิชาที่สอน (ปวส.):
      - 1. การออกแบบระบบไฟฟ้า (30104-2004):
          - บทที่ 1 พื้นฐานการออกแบบระบบไฟฟ้า:
              - เนื้อหาทฤษฎี บทที่ 1: design/ch1.md
              - ใบงานที่ 1: design/ws1.md
          - บทที่ 2 การคำนวณโหลดและสายไฟ:
              - เนื้อหาทฤษฎี บทที่ 2: design/ch2.md
              - ใบงานที่ 2: design/ws2.md
      - 2. การเขียนโปรแกรมฯ ควบคุมไฟฟ้า (30104-2008):
          - บทที่ 1 คำสั่งแสดงผล print():
              - เนื้อหาทฤษฎี บทที่ 1: programming/ch1.md
              - ใบงานที่ 1: programming/ws1.md
          - บทที่ 2 ตัวแปรและการรับค่า input():
              - เนื้อหาทฤษฎี บทที่ 2: programming/ch2.md
              - ใบงานที่ 2: programming/ws2.md
      - 3. การเขียนแบบไฟฟ้าด้วยคอมพิวเตอร์ (30104-2006):
          - บทที่ 1 การตั้งค่าหน้ากระดาษและสัญลักษณ์:
              - เนื้อหาทฤษฎี บทที่ 1: cad/ch1.md
              - ใบงานที่ 1: cad/ws1.md
          - บทที่ 2 การเขียนแบบวงจรกำลังและควบคุม:
              - เนื้อหาทฤษฎี บทที่ 2: cad/ch2.md
              - ใบงานที่ 2: cad/ws2.md
  - ผลงานโปรแกรมที่พัฒนา: software.md
