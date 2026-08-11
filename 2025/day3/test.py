inValue = "81111111111119"

l = list(map(int, list(inValue)))

n = 2
largest = []

# find biggest number, write it down, remove it from source list, repeat
for i in range(0,n):
    bigValue = max(l)
    bigIndex = l.index(bigValue)
    largest.append((bigIndex, bigValue))
    l[bigIndex] = 0

# get only the indices in order for n largest numbers
indices = []
for t in sorted(largest):
    indices.append(t[1])

outValue = "".join(list(map(str, indices)))

# test - verify that the output is not invalid
if len(outValue) != 2:
    print(f"ERR - invalid answer: {outValue}")
    exit(1)

print(outValue)

