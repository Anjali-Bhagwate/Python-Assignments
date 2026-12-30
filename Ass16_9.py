def DisplayEven():
    Count = 0
    No = 1

    while Count < 10:
        if No % 2 == 0:
            print(No, end=" ")
            Count = Count + 1

        No = No + 1

def main():
    DisplayEven()

if __name__ == "__main__":
    main()