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
        mid = int(len(n) / 2)
        if n[:mid] == n[mid:]:
            total += number

print(total)
