data = []
with open("input") as file:
#with open("example") as file:
    lines = [line.rstrip() for line in file]
    data = lines

print(data)
counts = {}
for num in data:
    if counts.get(num) == None:
        counts[num] = 1
    else:
        counts[num] += 1

top_3_keys = sorted(counts, key=counts.get, reverse=False)[:3]
print(top_3_keys)
ans = int(top_3_keys[0]) * int(top_3_keys[1]) * int(top_3_keys[2])
print(f"ans = {ans}")
