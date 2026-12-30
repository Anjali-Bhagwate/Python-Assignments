def Divisibility():
    No = int(input("Enter the Number: "))
    if No % 5==0:
        return True
    else:
        return False

def main():
    Ret = Divisibility()
    print(Ret)

if __name__ == "__main__":
    main()