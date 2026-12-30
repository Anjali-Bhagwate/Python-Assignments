def CountDigit():
    No = int(input("Enter Number to count digit: " ))
    sum = 0
    original_no = No

    while No > 0:
        digit = No % 10    #extracts last digit
        sum = sum + digit
        No = No // 10      #remove last digit

    print(f"Total Digits in {original_no} : {sum}")

def main():
    CountDigit()

if __name__=="__main__":
    main()