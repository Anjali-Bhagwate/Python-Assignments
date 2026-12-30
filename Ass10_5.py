def PrintOdd():
    No = int(input("Enter the number till which you need to print Odd: "))

    print(f"List of Odd Numbers till {No}:")
    for i in range(1,No+1):
        if i % 2 != 0:
            print(i)

def main():
    PrintOdd()

if __name__ == "__main__":
    main()


  
