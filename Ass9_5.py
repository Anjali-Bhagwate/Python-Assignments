def ChkDivisibility():
    No = int(input("Enter the Number to check : "))

    if No % 3 == 0 and No % 5 == 0:
        print("Divisible by 3 and 5...")

    elif No % 3 != 0 and No % 5 == 0:
        print("Number is divisible by 5 only, NOT by 3")

    elif No % 3 ==0 and No % 5 != 0:
        print("Number is divisible by 3 only, NOT by 5...")

    else:
        print("Not Divisible by 3 and 5...")

def main():
    ChkDivisibility()

if __name__ == "__main__":
    main()
