import math
product = "1859218592"

pLen = len(product)
halfPos = int(pLen / 2)

for size in range(halfPos, 1, -1):
    print(f"size: {size}, pLen: {pLen}")
    multiplier = math.ceil(pLen / size)
    findString = product[0:size]
    print(f"looking for {findString} * {multiplier} in string")

    if multiplier * findString == product:
        print("FOUND")
