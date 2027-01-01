import threading

def Summation(numbers):
    sum = 0
    for n in numbers:
        sum = sum + n
    return sum

def Multiplication(numbers):
    product = 1
    for n in numbers:
        product = product * n
    return product

def main():

    numbers = []
    size = int(input("Total elements to enter?: "))
    for i in range(size):
        no = int(input("Enter Element:"))
        numbers.append(no)

    print("Original List: ",numbers )

    Ret1 = Summation(numbers)
    Ret2 = Multiplication(numbers)
    print("Addition: ",Ret1)
    print("Product: ",Ret2)

    t1 = threading.Thread(target=Summation , args=(numbers,))
    t2 = threading.Thread(target=Multiplication , args=(numbers,))

    t1.start()
    t1.join()

    t2.start()
    t2.join()

if __name__ =="__main__":
    main()