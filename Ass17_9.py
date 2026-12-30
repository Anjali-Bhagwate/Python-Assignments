def CountDigits():
    No = int(input("Enter a number: "))
    Count = 0

    if No == 0:
        Count = 1

    while No > 0:
        No = No // 10
        Count = Count + 1

    return Count

def main():
    Ret = CountDigits()
    print("Number of digits:", Ret)

if __name__ == "__main__":
    main()