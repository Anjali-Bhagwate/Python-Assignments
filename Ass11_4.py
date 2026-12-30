def Reverse():
    No = int(input("Enter Number to Reverse: " ))
    rev = 0

    while No > 0:
        digit = No % 10
        rev = rev * 10 + digit
        No = No // 10
    print(f"Reverse is : {rev}")

def main():
    Reverse()

if __name__=="__main__":
    main()