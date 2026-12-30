def MinimumList():
    Size = int(input("Enter number of elements: "))
    Data = []

    for i in range(Size):
        No = int(input("Enter element: "))
        Data.append(No)

    Min = Data[0]

    for i in Data:
        if i < Min:
            Min = i

    return Min

def main():
    Ret = MinimumList()
    print("Minimum number:", Ret)

if __name__ == "__main__":
    main()