
import threading

Count = 0
Lock = threading.Lock()

def Increment():
    global Count

    for i in range(1000):
        with Lock:
            Count = Count + 1


def main():
    global Count

    t1 = threading.Thread(target=Increment)
    t2 = threading.Thread(target=Increment)
    t3 = threading.Thread(target=Increment)

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()

    print("Final Counter:", Count)


if __name__ == "__main__":
    main()
