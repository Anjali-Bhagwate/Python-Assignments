def DisplayBinary():
    No = int(input("Enter a number: "))
    Binary = ""

    if No == 0:
        Binary = "0"

    while No > 0:
        digit = No % 2
        Binary =str(digit) + Binary   #imp
        No = No // 2

    print("Binary equivalent:", Binary)

def main():
    DisplayBinary()

if __name__ == "__main__":
    main()