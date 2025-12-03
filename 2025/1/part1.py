import operator
import sys

with open(sys.argv[1]) as f:
    lines = f.readlines()

counting_zeroes = 0
dial = 50
for l in lines:
    rotation_direction = l[0]
    move = int(l[1:])

    if rotation_direction == "L":
        op = operator.sub
    if rotation_direction == "R":
        op = operator.add

    dial = op(dial, move) % 100

    if dial == 0:
        counting_zeroes += 1


print(counting_zeroes)

