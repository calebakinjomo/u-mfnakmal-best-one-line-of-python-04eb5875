# Best One Line of Python

[![Best One Line of Python](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/calebakinjomo/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/calebakinjomo/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on make.fun.

## The line

```python
import re; print(sorted(['img12.png','img10.png','img2.png','img1.png'],key=lambda s:[int(t) if t.isdigit() else t for t in re.split(r'(\d+)',s)]))
```

## What it does

Plain `sorted()` puts `img10.png` before `img2.png`, because it compares
character by character (`'1' < '2'`). This line sorts the way a human would:
it splits each filename into text and number chunks with a regex, compares
the number chunks as real numbers and the text chunks as text, so
`img1, img2, img10, img12` come out in the order you expect. It is the
natural-sort key, in one line, with no library.

```text
['img1.png', 'img2.png', 'img10.png', 'img12.png']
```

`main.py` writes this line to `/output/entry.txt`.
