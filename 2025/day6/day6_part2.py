from itertools import groupby

def isBreak(t):
    if all(c.isspace() for c in t):
        return True
    if all(c == "\n" for c in t):
        return True

def parseFile(path):
    with open(path) as f:
        columns = zip(*f)
    obj = list(columns)
    for i in range(0, len(obj)):
        if isBreak(obj[i]):
            obj[i] = None

    output = [list(group) for is_none, group in groupby(obj, lambda x: x == None) if not is_none]

    return output

def evaluate(src):
    opos = len(src[0])-1;operation = None
    for item in src:
        if not item[opos].isspace():
            operation = item[opos]

    print(f"operation is {operation}")

    src = [t[:-1] for t in src]
    src.reverse()
    src = [int("".join(tup)) for tup in src]

    print(src)
    equation = str(src[0])
    for i in range(1,len(src)):
        equation += f" {operation} {src[i]}"

    print(f"eq: {equation}")
    ans = eval(equation)
    print(f"answer: {ans}")
    return ans
    
def main():
    #dataset = parseFile("day6/example")
    dataset = parseFile("day6/input")
    total = 0
    for item in range(len(dataset)-1,-1,-1):
        total += evaluate(dataset[item])
    print(f"grand total: {total}")

if __name__ == "__main__":
    main()
