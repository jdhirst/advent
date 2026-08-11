import math

# Since the young Elf was just doing silly patterns, you can find the invalid IDs by looking for any ID which is made only of some sequence of digits repeated twice. So, 55 (5 twice), 6464 (64 twice), and 123123 (123 twice) would all be invalid IDs.

# None of the numbers have leading zeroes; 0101 isn't an ID at all. (101 is a valid ID that you would ignore.)

class ProductRange:
    lower = 0
    upper = 0
    invalidProducts = []

    def __init__(self, inputString):
        splitString = inputString.split("-")
        self.lower = splitString[0]
        self.upper = splitString[1]
        self.invalidProducts = []

    def findInvalid(self):
        for product in range(int(self.lower), int(self.upper)):
            if self.isInvalid(product):
                self.invalidProducts.append(product)

    def isInvalid(self, product):
        product = str(product)

        # Rule 1 - if product begins with zero, it is invalid
        if product[0] == "0":
            return True
        
        pLen = len(product)

        halfPos = int(pLen / 2)

        for size in range(halfPos, 0, -1):
            multiplier = math.floor(pLen / size)
            findString = product[0:size]

            if multiplier * findString == product:
                return True

    def getInvalid(self):
        return self.invalidProducts

if __name__ == "__main__":
    file = open("input").read()
    productRanges = file.split(',')

    print(f"number of product ranges: {len(productRanges)}")

    invalid = []
    for v in productRanges:
        pr = ProductRange(v)
        pr.findInvalid()
        invalid = invalid + pr.getInvalid()

    print(sum(invalid))
