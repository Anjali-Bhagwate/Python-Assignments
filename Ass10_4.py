def PrintEven():
    No = int(input("Enter the number till which you need to print Even: "))

    print(f"List of Even Numbers till {No}:")
    for i in range(1,No+1):
        if i % 2 == 0:
            print(i)

def main():
    PrintEven()

if __name__ == "__main__":
    main()
  
