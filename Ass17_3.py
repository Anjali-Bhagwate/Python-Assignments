def Factorial():
    No = int(input("Enter the Number: "))
    Fact = 1
    
    for i in range(1,No+1):
        Fact = Fact * i
    return Fact

def main():
    Ret = Factorial()
    print(Ret)

if __name__ == "__main__":
    main()