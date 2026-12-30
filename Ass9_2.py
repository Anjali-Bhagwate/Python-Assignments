#Using parameters and Arguments

def ChkGreater(No1 , No2):
    if No1 > No2:
        print("Number 1 is Greater :- ", No1)
    else:
        print("Number 2 is Greater :-" , No2)

def main():
    ChkGreater(10,20)

if __name__ == "__main__":
    main()


#By taking inputs from user

def ChkGreater():
    No1 = int(input("Enter No 1: "))
    No2 = int(input("Enter No 2: "))
    if No1 > No2:
        print("Number 1 is Greater :- ", No1)
    else:
        print("Number 2 is Greater :-" , No2)

def main():
    ChkGreater()

if __name__ == "__main__":
    main()



