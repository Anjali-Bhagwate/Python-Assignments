def DisplayPattern():
    No = int(input("Enter a number: "))

    for i in range(No):
        for j in range(1, No + 1):
            print(j, end=" ")

        print()

def main():
    DisplayPattern()

if __name__ == "__main__":
    main()