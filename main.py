import os

LINE = r"""import re; print(sorted(['img12.png','img10.png','img2.png','img1.png'],key=lambda s:[int(t) if t.isdigit() else t for t in re.split(r'(\d+)',s)]))"""

os.makedirs('/output', exist_ok=True)

compile(LINE, '<entry>', 'exec')  # fail loudly if the one-liner is not valid Python

with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(LINE)

# Self-check: the grader gates on 1-500 chars of non-whitespace UTF-8.
written = open('/output/entry.txt', encoding='utf-8').read()
assert written == LINE and 1 <= len(written.strip()) <= 500, 'entry.txt failed self-check'
