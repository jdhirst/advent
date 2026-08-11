from intervaltree import IntervalTree, Interval

def squashRanges(ranges):
    t = IntervalTree()

    for r in ranges:
        offset = r.split("-")
        a = int(offset[0])
        b = int(offset[1])

        t[a:b+1] = (a, b)

        t.merge_overlaps(strict=False)

    return (t)

def numFreshInRange(r):
    numFresh = r.end - r.begin
    print(f"between {r.begin} and {r.end} is {numFresh}")
    return numFresh

def main():
    global fresh
    fresh = []

    #with open("day5/example") as file:
    with open("day5/input") as file:
        buffer = file.read()
        buffer = buffer.split("\n\n")
        for range in buffer[0].split("\n"):
            fresh.append(range)

    fresh = squashRanges(fresh)
    print(f"prepared: \n{fresh}\n---\n")
    totalFresh = 0
    for r in list(fresh): 
        n = numFreshInRange(r)
        totalFresh += n

    print(f"total possible fresh: {totalFresh}")
if __name__ == "__main__":
    main()
