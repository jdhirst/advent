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

def get_distance(b):
    if cur > b:
        return (6 + b) - cur
    elif cur < b:
        return b - cur
    else:
        return 6

def get_ltr_distance(b):
    return get_distance(get_number(b))

def total_distance(data):
    prev = 0;total = 0
    for c in data:
        print(f"prev char: {get_colour(prev)} next char: {c}")
        next = get_number(c)
        global cur
        cur = prev
        d = get_distance(next)
        total += d
        print(f"distance: {d}")
        prev = get_number(c)
    return total

def get_farthest_index(data, c):
    global cur
    cur = c
    l = list(data)
    l = sorted(l, key = get_ltr_distance, reverse = True)
    return(l)

# main loop
sorted_list = get_farthest_index(data, 0)
s = ''.join(sorted_list)
print(f"total: {total_distance(s)}")

