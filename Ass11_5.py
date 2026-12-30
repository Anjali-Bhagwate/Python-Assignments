def Reverse():
    No = int(input("Enter Number to Reverse: " ))
    original_no = No
    rev = 0

    while No > 0:
        digit = No % 10
        rev = rev * 10 + digit
        No = No // 10
        
    if original_no == rev:
        print("Palindrome")
    else:
        print("Not Palindrome")

def main():
    Reverse()

if __name__=="__main__":
    main()