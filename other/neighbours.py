def isNeighbour(first_num, second_num):
    if first_num + 1 == second_num: 
        return True
    elif first_num - 1 == second_num:
        return True
    else:
        return False

def getLength(l):
    count = 0
    for i in range(0,len(l)-1):
        if isNeighbour(l[i], l[i+1]):
            count += 1
        else: 
            break
    print(f"sublist: {l} length: {count}")
    return count

def getLongestNeighbour(a_list):
    print(f"Original list: {a_list}\n")
    out = []

    for i in range(0,len(a_list)):
        out.append(getLength(a_list[i:]))

    largest = max(out)
    return largest

def main():
    a_list = [0,1,6,2,3,5,6,7,6,3]
    print(f"largest: {getLongestNeighbour(a_list)}")

if __name__ == "__main__":
    main()
