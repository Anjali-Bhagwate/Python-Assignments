def CheckNum():
    No = int(input("Enter the Number: "))
    
    if No > 0:
        print("Positive Number")
    elif No < 0:
        print("Negative Number")
    else:
        print("Zero")

def main():
    CheckNum()

if __name__ == "__main__":
    main()