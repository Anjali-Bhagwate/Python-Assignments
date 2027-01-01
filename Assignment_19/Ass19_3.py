from functools import reduce

Fun1 = lambda No : No >= 70 and No <= 90
Fun2 = lambda No : No + 10
Fun3 = lambda No1 , No2 : No1 * No2

def main():

    Size = int(input("Enter number of elements: "))
    Data = []

    for i in range(Size):
        No = int(input("Enter element: "))
        Data.append(No)

    print("Input List" , Data)

    FData = list(filter(Fun1,Data))
    print("Data after Filter: ", FData)

    MData = list(map(Fun2,FData))
    print("Data after Map: ", MData)

    RData = reduce(Fun3 , MData)
    print("Data after Reduce: ", RData)

if __name__ == "__main__":
    main()