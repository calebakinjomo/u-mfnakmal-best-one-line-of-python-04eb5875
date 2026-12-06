import os

LINE = r"""import re; print(sorted(['img12.png','img10.png','img2.png','img1.png'],key=lambda s:[int(t) if t.isdigit() else t for t in re.split(r'(\d+)',s)]))"""

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(LINE)
