#!/usr/bin/env python3
import sys,re,json
from collections import defaultdict
STOP=set("a an and are as at be been but by for from had has have he her his i in is it its of on or our she that the their them there these they this to was we were will with you your".split())
for line in sys.stdin:
    if "\t" not in line: continue
    name,text=line.rstrip("\n").split("\t",1)
    positions=defaultdict(list)
    for i,t in enumerate(w for w in re.findall(r"[a-z0-9]+",text.lower()) if len(w)>1 and w not in STOP):
        positions[t].append(i)
    for term,values in positions.items():
        print(term+"\t"+json.dumps({name:values},separators=(",",":")))
