# day 1

class LockCounter:
    def __init__(self):
        self.position = 50
        self.zeroCount = 0
    def getPos(self):
        return f"position: {self.position}"
    def rotateLeft(self, clicks):
        newPosition = self.position - int(clicks)
        while newPosition < 0:
            newPosition = 100 + newPosition
        self.position = newPosition

    def rotateRight(self, clicks):
        newPosition = self.position + int(clicks)
        while newPosition > 99:
            newPosition = newPosition - 100
        self.position = newPosition

    def rotate(self, command):
        action = command[0]
        if action == "L":
            self.rotateLeft(command[1:])
        elif action == "R":
            self.rotateRight(command[1:])
        else:
            print("oops!")
        if self.position == 0:
            self.zeroCount += 1

if __name__ == "__main__":
    file = open("input.txt")
    lock = LockCounter()
    counter = 0
    for line in file:
        lock.rotate(line)
    print(f"password: {lock.zeroCount}")
