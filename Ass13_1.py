def AreaRectangle():
    length = int(input("Enter the Length: "))
    width = int(input("Enter the Width: "))

    Area = length * width
    print(f"Area of Rectangle is: {Area}")
    
def main():
    AreaRectangle()

if __name__ == "__main__":
    main()