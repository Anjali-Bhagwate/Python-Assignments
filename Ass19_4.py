from functools import reduce

def main():

    Size = int(input("Enter number of elements: "))
    Data = []

    for i in range(Size):
        No = int(input("Enter element: "))
        Data.append(No)

    print("Input List" , Data)

    FData = list(filter(lambda No : No % 2==0,Data))
    print("Data after Filter: ", FData)

    MData = list(map(lambda No : No ** 2,FData))
    print("Data after Map: ", MData)

    RData = reduce(lambda No1 , No2 : No1 + No2 , MData)
    print("Data after Reduce: ", RData)

if __name__ == "__main__":
    main()