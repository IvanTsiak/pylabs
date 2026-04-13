from pathlib import Path
from data import folders, CODE_LIST, WHITE_LIST

def kind(extension):
    if extension in CODE_LIST:
        return "C"
    elif extension in WHITE_LIST:
        return "W"
    else:
        return "O"

d = dict()

for folder in folders:
    root = Path(folder)
    for el in root.glob("**/*"):
        if el.is_file():
            sf = el.suffix
            d[sf] = d[sf] = d.setdefault(sf, 0) + 1
sf_cnt = list(d.items())
sf_cnt.sort(key = lambda el: (el[1], el[0]), reverse=True)
print(sf_cnt)

for sf, num in sf_cnt:
    print(f"{sf:.<25}{num:.^10}{kind(sf):.>10}")