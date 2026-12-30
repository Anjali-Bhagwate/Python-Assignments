def Frequency():
    Size = int(input("Enter number of elements: "))
    Data = []

    for i in range(Size):
        No = int(input("Enter element: "))
        Data.append(No)

    Search = int(input("Enter element to search: "))
    Count = 0

    for i in Data:
        if i == Search:
            Count = Count + 1

    return Count


def main():
    Ret = Frequency()
    print("Frequency:", Ret)

if __name__ == "__main__":
    main()