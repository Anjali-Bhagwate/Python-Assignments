import Arithmetic

def Calculate():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    print("Addition:", Arithmetic.Add(No1, No2))
    print("Subtraction:", Arithmetic.Sub(No1, No2))
    print("Multiplication:", Arithmetic.Mult(No1, No2))

    if No2 != 0:
        print("Division:", Arithmetic.Div(No1, No2))
    else:
        print("Division is not possible")

def main():
    Calculate()

if __name__ == "__main__":
    main()