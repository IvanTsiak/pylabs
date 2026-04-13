import sys
from datetime import datetime as dt
from pathlib import Path
from data import folders, CODE_LIST, WHITE_LIST
from functions import created_at, lines_counter

d = dict()

for folder in folders:
    root = Path(folder)
    for el in root.glob("**/*"):
        sf = el.suffix
        if sf in WHITE_LIST:
            cr_at = created_at(el)
            if cr_at >= (2024, 9):
                data = d.setdefault(cr_at, [0, 0, 0])
                data[0] +=1
                data[1] += el.stat().st_size

                if sf in CODE_LIST:
                    data[2] += lines_counter(el)

sf_cnt = list(d.items())
sf_cnt.sort()

for k, v in sf_cnt:
    avg_size = v[1] / v[0]
    avg_lines = v[2] / v[0]

    print(f"{k[0]:<6} {k[1]:0>2} {v[0]:^8} {v[1]:<10} {v[2]:<10} {avg_size:<10.0f} {avg_lines:<10.0f}")