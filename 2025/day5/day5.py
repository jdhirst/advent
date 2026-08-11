def isFresh(ingredient):
    for r in fresh:
        if isFreshInRange(ingredient, r):
            #print(f"{ingredient} is fresh since it lies between {r}")
            return True

def isFreshInRange(ingredient, r):
    if len(ingredient) == 0:
        return False

    ingredient = int(ingredient)
    offset = r.split("-")
    if (ingredient >= int(offset[0])) and (ingredient <= int(offset[1])):
        return True

def main():
    global fresh
    fresh = []
    ingredients = []

    #with open("example") as file:
    with open("input") as file:
        buffer = file.read()
        buffer = buffer.split("\n\n")
        for range in buffer[0].split("\n"):
            fresh.append(range)
        for item in buffer[1].split("\n"):
            ingredients.append(item)

    totalFresh = 0
    for ingredient in ingredients:
        if isFresh(ingredient):
            totalFresh += 1

    print(f"total fresh: {totalFresh}")
if __name__ == "__main__":
    main()
