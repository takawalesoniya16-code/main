#3. Write a program which accepts one number and prints factorial of that number. 
# Input: 5
#  Output: 120
def Factorial():
    Num = (int(input("Enter the number : ")))


    if Num < 0:
       print("Factorial is not defined for negative numbers.")
    else:
      result = 1
    for i in range(2, Num + 1):
        result *= i
    print(result)

def main():
    Factorial()

if __name__ == "__main__":
    main()