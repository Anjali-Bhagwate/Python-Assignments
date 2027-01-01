import threading

def MaxThread(numbers):
    max = numbers[0]

    for n in numbers:
        if n > max:
            max = n
    print("\nMaximum Element from list:  ",max)

def MinThread(numbers):
    min = numbers[0]

    for n in numbers:
        if n < min:
            min = n
    print("\nMinimum Element from list:  ",min)
    
def main():
    numbers = []
    size = int(input("How many numbers you want to add? : "))
    for i in range(size):
        no = int(input("Enter the Element: "))
        numbers.append(no)
    print("Original List: ",numbers)

    t1 = threading.Thread(target=MaxThread ,name="Thraed1", args=(numbers,))
    t2 = threading.Thread(target=MinThread ,name="Thraed2" ,args=(numbers,))

    t1.start()
    t1.join()

    t2.start()
    t2.join()

if __name__ == "__main__":
    main()