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
        if dial == 0:
            zero_crossings = move // 100
        elif move >= dial:
            zero_crossings = 1 + (move - dial) // 100
        else:
            zero_crossings = 0
    elif rotation_direction == "R":
        op = operator.add
        zero_crossings = (dial + move) // 100

    counting_zeroes += zero_crossings
    dial = op(dial, move) % 100
print(counting_zeroes)

