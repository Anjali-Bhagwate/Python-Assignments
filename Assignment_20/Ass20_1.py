import threading

def Even():
    Count = 0
    No = 1
    print("Even numbers:")
    while Count < 10:
        if No % 2 == 0:
            print(No, end=" ")
            Count = Count + 1

        No = No + 1

def Odd():
    Count = 0
    No = 1
    print("\n\nOdd numbers:")
    while Count < 10:
        if No % 2 != 0:
            print(No, end=" ")
            Count = Count + 1

        No = No + 1

def main():
    t1 = threading.Thread(target=Even)
    t2 = threading.Thread(target=Odd)
    t1.start()
    t2.start()

if __name__=="__main__":
    main()

