def SumList():
    Size = int(input("Enter number of elements: "))
    Data = []

    for i in range(Size):
        No = int(input("Enter element: "))
        Data.append(No)

    Sum = 0

    for i in Data:
        Sum = Sum + i

    return Sum

def main():
    Ret = SumList()
    print("Addition:", Ret)

if __name__ == "__main__":
    main()