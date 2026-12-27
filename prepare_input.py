from pathlib import Path
import sys
for p in sorted(Path(sys.argv[1]).glob("*.txt")):
    print(p.name+"\t"+" ".join(p.read_text(encoding="utf-8").split()))
