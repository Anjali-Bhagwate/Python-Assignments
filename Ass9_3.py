#Using Parameters and Arguments

def Square(No):
    Ans = No ** 2
    print(f"Square of {No} is {Ans}")

def main():
    Square(56)

if __name__ == "__main__":
    main()


#By taking input from user

def Square():
    No = int(input("Enter the Number: "))
    Ans = No ** 2
    print(f"Square of {No} is {Ans}")

def main():
    Square()

if __name__ == "__main__":
    main()