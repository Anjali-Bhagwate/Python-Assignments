def MaximumList():
    Size = int(input("Enter number of elements: "))
    Data = []

    for i in range(Size):
        No = int(input("Enter element: "))
        Data.append(No)

    Max = Data[0]

    for i in Data:
        if i > Max:
            Max = i

    return Max

def main():
    Ret = MaximumList()
    print("Maximum number:", Ret)

if __name__ == "__main__":
    main()