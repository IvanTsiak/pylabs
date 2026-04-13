import sys
from datetime import datetime as dt

def lines_counter(path):
    notempty_lines = 0
    if path.stat().st_size < 2**20:
        with open(path, encoding='utf-8') as f:
            for s in f:
                if not s.isspace():
                    notempty_lines += 1
    return notempty_lines

def created_at(path):
    if sys.platform.startswith('win'):
        ctime = path.stat().st_birthtime
    else:
        ctime = path.stat().st_ctime
    cdate = dt.fromtimestamp(ctime)
    
    return cdate.year, cdate.month