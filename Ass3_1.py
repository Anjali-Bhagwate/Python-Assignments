# Q.1]  Write a function to accept two numbers and return their multiplication.

def Multiplition(No1 , No2):
    Result = 0
    Result = No1 * No2
    return Result

def main():
    Value1 = int(input("Enter No 1: "))
    Value2 = int(input("Enter No 2: "))

    Sum = Multiplition(Value1,Value2)

    print("Multiplition is:" ,Sum)

if __name__== "__main__":
    main()










