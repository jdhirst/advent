import os
cur_dir = os.path.abspath(os.path.dirname(__file__))

data = ""

with open(f"{cur_dir}/input") as file:
#with open(f"{cur_dir}/example") as file:
    lines = [line.rstrip() for line in file]
    data = lines[0]

def get_colour(val):
    colour_key = "roygbv"
    return colour_key[val]

def get_number(val):
    colour_key = "roygbv"
    return colour_key.index(val)

def remove_base(val):
    return val % 6

def get_distance(a, b):
    if a > b:
        return (6 + b) - a
    elif a < b:
        return b - a
    else:
        return 6

# main loop
prev = 0;total = 0
for c in data:
    print(f"prev char: {get_colour(prev)} next char: {c}")
    next = get_number(c)
    d = get_distance(prev, next)
    total += d
    print(f"distance: {d}")
    prev = get_number(c)

print(f"total distance: {total}")
