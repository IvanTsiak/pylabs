import sys
import csv
from datetime import datetime as dt
from pathlib import Path
from data import folders, CODE_LIST, WHITE_LIST
from functions import created_at, lines_counter

d = dict()

headers = ["year", "mon", "ext", "cnt", "size", "lines"]

for folder in folders:
    root = Path(folder)
    for el in root.glob("**/*"):
        if el.is_file():
            sf = el.suffix
            cr_at = created_at(el)
            data = d.setdefault((*cr_at, sf), [0, 0, 0])
            data[0] +=1
            data[1] += el.stat().st_size

            if sf in CODE_LIST:
                data[2] += lines_counter(el)

ls = []
sorted_data = sorted(d.items())

for k, v in sorted_data:
    row = list(k) + v
    if row[5] == 0:
        row[5] = None
    ls.append(row)

with open('lab1_1.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    for row in ls:
        writer.writerow(row)
