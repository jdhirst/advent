import os
cur_dir = os.path.abspath(os.path.dirname(__file__))

grid = []

with open(f"{cur_dir}/input") as file:
#with open(f"{cur_dir}/example") as file:
    lines = [line.rstrip() for line in file]
    grid = lines

points = set()
squares = set()

for y, row in enumerate(grid):
    for x, character in enumerate(row):
        if character == "#":
            points.add((x,y))

#print(f"points: {points}")

for p1 in points:
    filtered = {(x, y) for x, y in points if (x == p1[0] and y != p1[1])}

    for p2 in filtered:
        p3 = None;p4 = None

        # size of the square between first two points in x axis
        distance = abs(p1[1] - p2[1])

        # check for p3 / p4 (positive)
        p3p = (p1[0]+ distance,p1[1])
        p4p = (p2[0]+ distance,p2[1])

        #print(f"{p1=}, {p2=}, {distance=}")
        #print(f"{p3p=}, {p4p=}")

        # check for p3 / p4 (negative)
        p3n = (p1[0]- distance,p1[1])
        p4n = (p2[0]- distance,p2[1])

        # search for squares
        r = set()
        if (p3p in points) and (p4p in points):
            square = frozenset({p1,p2,p3p,p4p})
            r.add(square)
        elif (p3n in points) and (p4n in points):
            square = frozenset({p1,p2,p3n,p4n})
            r.add(square)

        if len(r) > 0:
            squares |= r

print(f"squares: {len(squares)}")
