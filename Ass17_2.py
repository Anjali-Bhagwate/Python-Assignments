def DisplayPattern():
    No = int(input("Enter a number: "))

    for i in range(No):
        for j in range(No):
            print("*", end=" ")

        print()

def main():
    DisplayPattern()

if __name__ == "__main__":
    main()