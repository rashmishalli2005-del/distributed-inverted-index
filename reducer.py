#!/usr/bin/env python3
"""Associative aggregation: can be reused as the combiner."""
import sys,json
from collections import defaultdict
current=None
postings=defaultdict(list)
def emit():
    if current is not None:
        print(current+"\t"+json.dumps({d:sorted(p) for d,p in postings.items()},separators=(",",":"),sort_keys=True))
for line in sys.stdin:
    if "\t" not in line: continue
    term,encoded=line.rstrip("\n").split("\t",1)
    if term!=current:
        emit()
        current=term
        postings=defaultdict(list)
    for doc,positions in json.loads(encoded).items():
        postings[doc].extend(positions)
emit()
