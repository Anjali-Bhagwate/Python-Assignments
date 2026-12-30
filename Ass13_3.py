def PerfectNo():
    No = int(input("Enter ther Number: "))
    original_no = No
    sum = 0

    for i in range(1,No):
        if No % i ==0:
            sum = sum + i
            
    if original_no == sum:
        print("Perfect Number...")
    else:
        print("Not a Perfect Number...")

def main():
    PerfectNo()

if __name__ == "__main__":
    main()