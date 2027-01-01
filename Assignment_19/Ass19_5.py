from functools import reduce

def Prime(No):
    count = 0
    for i in range(1, No+1):
        if No % i == 0:
            count = count +1
    if count == 2:
        return True
    else:
        return False

def main():

    Size = int(input("Enter number of elements: "))
    Data = []

    for i in range(Size):
        No = int(input("Enter element: "))
        Data.append(No)

    print("Input List" , Data)

    FData = list(filter(Prime,Data))
    print("Data after Filter: ", FData)

    MData = list(map(lambda No : No * 2,FData))
    print("Data after Map: ", MData)

    RData = reduce(lambda No1 , No2 : No1 if No1 > No2 else No2, MData)
    print("Data after Reduce: ", RData)

if __name__ == "__main__":
    main()


