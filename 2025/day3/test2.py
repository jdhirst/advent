

#####
# look for the largest digit to the left of the number of digits we need

# set all preceeding digits to zero

# decrement cutoff by one

# look for next largest digit between beginning of list and cutoff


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
    bigIndex = l.index(bigValue)

    #print(f"found biggest nr {bigValue} at position {bigIndex}")
    return (bigIndex, bigValue)

if __name__ == "__main__":

    inValue = "81111111111119"
    # expected 8119

    l = list(map(int, list(inValue)))

    n = 4
    largest = []
    ctr = 0

    ### BRAIN HERE ###

    leftOffset = 0
    # possible off-by-one error >.<
    rightOffset = (len(l) - n) + 1

    for i in range(0,n):
        #print(f"l: {leftOffset} r: {rightOffset}")
        largest.append(getLargestWithOffset(l.copy(), leftOffset, rightOffset))
        leftOffset = largest[i][0]+1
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

    print(outValue)

