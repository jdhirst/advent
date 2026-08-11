global grid
grid = []

def parseFile(path):
    with open(path) as file:
        for line in file:
            grid.append([item for item in line.rstrip().split()])

def evaluate(position):
    operation = grid[-1][position]

    numbers = len(grid)-1 # 3 for example, 4 for input data
    equation = grid[0][position]
    for i in range(0,numbers-1):
        equation += f" {operation} {grid[i+1][position]}"

    print(f"eq: {equation}")
    ans = eval(equation)
    print(f"answer: {ans}")
    return ans
    
def main():
    #parseFile("day6/example")
    parseFile("day6/input")
    total = 0
    for i in range(0,len(grid[0])):
        total += evaluate(i)
    print(f"grand total: {total}")

if __name__ == "__main__":
    main()
