def Check():
    char = input("Enter Character: ")

    if char in "AEIOUaeiou":
        print("Vowel")
    else:
        print("Consonant")

def main():
    Check()

if __name__=="__main__":
    main()