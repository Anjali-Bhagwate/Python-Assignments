import threading

def Small(str):

    count = 0

    for ch in str:
        if ch.islower():
            count = count + 1
    print("Total lowercase characters: ", count)
    print("Thread ID is : ",threading.get_ident())
    print("Thread Name is : ",threading.current_thread().name)

def Capital(str):

    count = 0
    
    for ch in str:
        if ch.isupper():
            count = count + 1
    print("Total uppercase characters: ", count)
    print("Thread ID is : ",threading.get_ident())
    print("Thread Name is : ",threading.current_thread().name)

def Digits(str):

    count = 0

    for d in str:
        if d.isdigit():
            count = count + 1
    print("Total Digits : ", count)
    print("Thread ID is : ",threading.get_ident())
    print("Thread Name is : ",threading.current_thread().name)
  


def main():

    str = input("Enter : ")

    t1 = threading.Thread(target=Small , name="Small", args=(str,))
    t2 = threading.Thread(target=Capital , name="Capital", args=(str,))
    t3 = threading.Thread(target=Digits , name="Digits", args=(str,))

    t1.start()
    t1.join()

    t2.start()
    t2.join()

    t3.start()
    t3.join()

if __name__ == "__main__":
    main()