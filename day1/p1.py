data = list(filter(lambda x: x, open(0).read().split('\n')))
rotations = list(map(lambda x: (x[0], int(x[1:])), data))

curr = 50
res = 0

for dir, dist in rotations:
    if curr == 0:
        res += 1

    if dir == 'L':
        curr = (curr - dist) % 100
    else:
        curr = (curr + dist) % 100

print(f"Answer: {res}")