def CountDigit():
    No = int(input("Enter Number to count digit: " ))
    count = 0
    original_no = No

    while No > 0:
        No = No // 10  #remove last digit
        count = count + 1

    print(f"Total Digits in {original_no} : {count}")

def main():
    CountDigit()

if __name__=="__main__":
    main()