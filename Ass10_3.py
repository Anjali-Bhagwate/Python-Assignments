def Factorial():
    No = int(input("Enter the Number: "))
    Fact = 1
    
    for i in range(1,No+1):
        Fact = Fact * i
    print(f"Factorial of {No} : {Fact}")

def main():
    Factorial()

if __name__ == "__main__":
    main()


#in factorial we need to perform multiplication that'swhy we assign fact=1 not fact=0
#If we initialize it with 0, every multiplication will result in 0 because any number multiplied by 0 is 0