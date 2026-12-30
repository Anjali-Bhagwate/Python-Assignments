def Table():
    No = int(input("Enter the Number: "))
    for i in range(1,11):
        print(No * i , end=" ")
        # print(f"{No} * {i} = {No * i}")

def main():
    Table()

if __name__ == "__main__":
    main()