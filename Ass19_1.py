Power = lambda No : 2**No

def main():
    No = int(input("Number : "))

    Ret = Power(No)
    print(f"Power of {No} is {Ret}" )

if __name__ == "__main__":
    main()