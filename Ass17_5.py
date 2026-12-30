def isPrime():
    No = int(input("Enter the Number to check wheater it is Prime or not? : "))
    count = 0

    for i in range(1,No+1):
        if No % i == 0:
            count = count + 1
            
    if count == 2 and No > 1:
       return True
    else:
        return False

def main():
    Ret = isPrime()
    print(Ret)

if __name__=="__main__":
    main()


        