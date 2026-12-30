def SumFactors():
    No = int(input("Enter a number: "))
    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    return Sum

def main():
    Ret = SumFactors()
    print("Addition of factors:", Ret)

if __name__ == "__main__":
    main()