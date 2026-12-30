import MarvellousNum


def ListPrime():
    Size = int(input("Enter number of elements: "))
    Data = []

    for i in range(Size):
        No = int(input("Enter element: "))
        Data.append(No)

    Sum = 0

    for i in Data:
        if MarvellousNum.ChkPrime(i):
            Sum = Sum + i

    return Sum

def main():
    Ret = ListPrime()
    print("Addition of prime numbers:", Ret)

if __name__ == "__main__":
    main()