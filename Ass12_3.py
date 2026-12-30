def ArithmeticOperations():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    print(f"Addition: {No1 + No2}")
    print(f"Subtraction: {No1 - No2}")
    print(f"Multiplication: {No1 * No2}")

    if No2 != 0:
        print("Division:", No1 / No2)
    else:
        print("Division is not possible")

def main():
    ArithmeticOperations()

if __name__ == "__main__":
    main()