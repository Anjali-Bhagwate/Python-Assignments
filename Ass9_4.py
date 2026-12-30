#Using Parameters and Arguments

def Cube(No):
    Ans = No ** 3
    print(f"Cube of {No} is {Ans}")

def main():
    Cube(5)

if __name__ == "__main__":
    main()


# By taking input from user

def Cube():
    No = int(input("Enter the Number: "))
    Ans = No ** 3
    print(f"Cube of {No} is {Ans}")

def main():
    Cube()

if __name__ == "__main__":
    main()


