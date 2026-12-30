def SumDigits():
    No = int(input("Enter a number: "))
    Sum = 0

    while No > 0:
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10

    return Sum

def main():
    Ret = SumDigits()
    print("Addition of digits:", Ret)

if __name__ == "__main__":
    main()