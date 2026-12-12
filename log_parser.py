import sys, re
from collections import Counter

path = sys.argv[1] if len(sys.argv) > 1 else "/var/log/syslog"
counts = Counter()
with open(path, errors="ignore") as f:
    for line in f:
        m = re.search(r"\b(ERROR|WARN(?:ING)?|INFO|CRITICAL|FAILED)\b", line, re.I)
        if m:
            counts[m.group(1).upper()] += 1
for level, n in counts.most_common():
    print(f"{level}: {n}")
