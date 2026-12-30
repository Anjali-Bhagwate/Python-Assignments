def SumNaturalNos():
    No = int(input("Enter the Number: "))
    sum = 0
    for i in range(1,No+1):
        sum = sum + i

    print(sum)

def main():
    SumNaturalNos()

if __name__ == "__main__":
    main()