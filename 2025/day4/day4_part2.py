import copy

class GridArray:
    def __init__(self, grid):
        self.grid = copy.deepcopy(grid)
        self.resultGrid = copy.deepcopy(grid)

    # get the contents of a space by its coords
    def isPopulated(self, x, y):
        coord = (x, y)
        edgeX = len(self.grid[0])
        edgeY = len(self.grid)

        # if we see a coordinate outside of real space, it must be unpopulated
        if (coord[0] < 0) or (coord[0] >= edgeX):
            return False
        if (coord[1] < 0) or (coord[1] >= edgeY):
            return False

        if self.grid[coord[0]][coord[1]] == "@":
            return True
        if self.grid[coord[0]][coord[1]] == ".":
            return False
        else: 
            print("Fatal error")
            exit(1)

    # return the number of populated places around a given coord
    def getAdjacent(self, coord):
        adjacentRolls = 0

        # cardinals
        if self.isPopulated((coord[0]+1), (coord[1])):
            adjacentRolls += 1
        if self.isPopulated((coord[0]), (coord[1]+1)):
            adjacentRolls += 1
        if self.isPopulated((coord[0]-1), (coord[1])):
            adjacentRolls += 1
        if self.isPopulated((coord[0]), (coord[1]-1)):
            adjacentRolls += 1

        # intercardinals
        if self.isPopulated((coord[0]+1), (coord[1]+1)):
            adjacentRolls += 1
        if self.isPopulated((coord[0]+1), (coord[1]-1)):
            adjacentRolls += 1
        if self.isPopulated((coord[0]-1), (coord[1]+1)):
            adjacentRolls += 1
        if self.isPopulated((coord[0]-1), (coord[1]-1)):
            adjacentRolls += 1

        return adjacentRolls

    def processGrid(self):
        totalRolls = 0
        while True:
            rollsThisRound = 0
            for x in range(0,len(self.grid)):
                for y in range(0,len(self.grid[0])):
                    if self.isPopulated(x, y):
                        adjacent = self.getAdjacent((x, y))
                        if adjacent < 4:
                            self.grid[x][y] = "."
                            self.resultGrid[x][y] = "x"
                            rollsThisRound += 1
            totalRolls += rollsThisRound
            print(f"found {rollsThisRound} removable rolls this round")

            for line in self.resultGrid:
                print(line)

            self.resultGrid = copy.deepcopy(self.grid)

            if rollsThisRound == 0:
                break
        
        return totalRolls

def main():
    example = ["..@@.@@@@.","@@@.@.@.@@","@@@@@.@.@@","@.@@@@..@.","@@.@@@@.@@",".@@@@@@@.@",".@.@.@.@@@","@.@@@.@@@@",".@@@@@@@@.","@.@.@@@.@."]

    grid = []
    #for item in example:
    #    grid.append([char for char in item])
    
    with open("input") as file:
        for line in file:
            grid.append([char for char in line.rstrip()])

    print("Before processing: ")
    for line in grid:
        print(line)

    array = GridArray(grid)
    numRolls = array.processGrid()

    print(f"Number of rolls accessible: {numRolls}")

if __name__ == "__main__":
    main()