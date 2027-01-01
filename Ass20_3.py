import threading

def EvenList(numbers):
    sum = 0
    even_list = []
    for n in numbers:
        if n % 2==0:
            even_list.append(n)
            sum = sum + n

    print("Even Elements:", even_list)
    print("Sum of All Even :" , sum)

def OddList(numbers):
    sum = 0
    odd_list = []
    for n in numbers:
        if n % 2!=0:
            odd_list.append(n)
            sum = sum + n

    print("Odd Elements:", odd_list)
    print("Sum of all Odd :" , sum)

def main():

    numbers = []
    size = int(input("Number of elements: "))

    for i in range(size):
        no = int(input("Enter Element: "))
        numbers.append(no)


    T1 = threading.Thread(target=EvenList , name="EvenList" , args=(numbers,))
    T2 = threading.Thread(target=OddList , name="OddList" , args = (numbers,))

    T1.start()
    T2.start()

    T1.join()
    T2.join()

if __name__ == "__main__":
    main()

        