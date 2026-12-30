def PrintFactors():
   No = int(input("Enter the Number: "))

   print(f"Factors of {No} :")
   for i in range(1 , No+1):
       if No % i == 0:
           print(i)



def main():
    PrintFactors()

if __name__=="__main__":
    main()