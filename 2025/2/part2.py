import re
import sys

with open(sys.argv[1]) as f:
    ranges = f.read().split(",")

total = 0
for r in ranges:
    start, end = r.split("-")
    start = int(start)
    end = int(end)
    for number in range(start, end+1):
        n = str(number)
        if re.fullmatch(r"(\d+)\1+", n):
            print(n)
            total += number

print(total)
