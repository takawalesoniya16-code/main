#2. Write a program which accepts one number and prints sum of first N natural numbers.

def SumNatural():
    n = int(input("Enter a positive integer : "))
    
    if n < 1:
            print("Please enter a natural number (1 or greater).")
    else:
         total = n * (n + 1) // 2
         
    print("Sum of first natural numbers is: ",total)

def main():
    SumNatural()

if __name__ == "__main__":
    main()
