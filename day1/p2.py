data = list(filter(lambda x: x, open(0).read().split('\n')))
rotations = list(map(lambda x: (x[0], int(x[1:])), data))

curr = 50
res = 0

for dir, dist in rotations:
    if dir == 'L':
        div, mod = divmod(-dist, -100)
        res += div
        if curr != 0 and curr + mod <= 0:
            res += 1
        curr = (curr - dist) % 100
    else:
        div, mod = divmod(dist, 100)
        res += div 
        if curr + mod >= 100:
            res += 1
        curr = (curr + dist) % 100

print(f"Answer: {res}")
