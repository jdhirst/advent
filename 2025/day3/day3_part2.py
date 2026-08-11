# Returns the largest number to the left of the offset
def getLargestWithOffset(l, leftOffset, rightOffset):
    #print(f"pre-zero debug: {l}")

    # zero out right-side digits
    if rightOffset != 0:
        l[rightOffset:] = [0]*(rightOffset - len(l))

    # zero out left-side digits
    if leftOffset != 0:
        l[:leftOffset] = [0]*(leftOffset - len(l))

    #print(f"post-zero debug: {l}")

    bigValue = max(l)
    bigIndex = l.index(bigValue) + leftOffset

    #print(f"found biggest nr {bigValue} at position {bigIndex}")
    return (bigIndex, bigValue)

def findBatteries(bank):
    l = list(map(int, list(bank)))

    n = 12
    largest = []

    leftOffset = 0
    rightOffset = (len(l) - n) + 1

    for i in range(0,n):
        #print(f"\n\niteration {i}")
        #print(f"l: {leftOffset} r: {rightOffset}")
        
        found = getLargestWithOffset(l.copy(), leftOffset, rightOffset)

        largest.append(found)

        #print(f"largest: {largest}")
        leftOffset = largest[-1][0]+1
        rightOffset += 1

    # get only the indices in order for n largest numbers
    indices = []
    for t in largest:
        indices.append(t[1])

    outValue = "".join(list(map(str, indices)))

    # test - verify that the output is not invalid
    if len(outValue) != n:
        print(f"ERR - invalid answer: {outValue}")
        exit(1)

    return(int(outValue))

if __name__ == "__main__":
    file = open("input")

    batteries = []

    example = [
        "987654321111111",
        "811111111111119",
        "234234234234278",
        "818181911112111"
    ]
    #for line in example:
    #    batteries.append(findBatteries(line.rstrip()))

    with open("input") as file:
        for line in file:
            batteries.append(findBatteries(line.rstrip()))

    print(f"sum of all chosen batteries: {sum(batteries)}")
