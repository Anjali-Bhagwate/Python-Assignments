import threading

def ChkPrime(No):

    count = 0
    if No <= 1:
        return False
    
    for i in range(1, No+1):
        if No%i==0:
            count = count + 1 
    if count == 2:
        return True
    else:
        return False
        
def PrimeThread(numbers):
    print("Prime Numbers: ")

    for n in numbers:
        if ChkPrime(n):
            print(n , end=" ")
    print()

def NonPrimeThread(numbers):
    print("Non Prime Numbers: ")

    for n in numbers:
        if not ChkPrime(n):
            print(n , end=" ")
    print()

def main():

    numbers = []

    Size = int(input("How many elements you want to enter?: "))
    for n in range(Size):
        no = int(input("Enter Element: "))
        numbers.append(no)

    print("List of elements", numbers)

    t1 = threading.Thread(target=PrimeThread, args=(numbers,), name="Prime")
    t2 = threading.Thread(target=NonPrimeThread, args=(numbers,), name="NonPrime")

    t1.start()
    t2.start()

    t1.join()
    t2.join()


if __name__ == "__main__":
    main()


