

def findBatteries(bank):
    l = list(map(int, list(bank)))

    n = 2 # number of batteries (might be useful to adjust later :p)
    largest = []

    # find biggest number, write it down, remove it from source list, repeat
    for i in range(0,n):
        bigValue = max(l)
        bigIndex = l.index(bigValue)

        #print(f"index: {bigIndex} len: {len(l)}")

        # don't zero out preceeding numbers if index is last
        if bigIndex+1 != len(l):
            l[0:bigIndex] = [0]*bigIndex

        largest.append((bigIndex, bigValue))
        l[bigIndex] = 0

    #print(f"largest: {largest} list: {l}")
    # get only the indices in order for n largest numbers
    indices = []
    for t in sorted(largest):
        indices.append(t[1])

    # convert list of integers to list of strings and join to a single number string
    outValue = "".join(list(map(str, indices)))

    # test - verify that the output is not invalid
    if len(outValue) != 2:
        print(f"ERR - invalid answer: {outValue}")
        exit(1)

    print(f"bank result: {outValue}")
    # return battery voltage as an integer
    return int(outValue)

if __name__ == "__main__":
    file = open("input")

    batteries = []

    with open("input") as file:
        for line in file:
            batteries.append(findBatteries(line.rstrip()))

    print(f"sum of all chosen batteries: {sum(batteries)}")
