#2.Write a program which contains one function ChkGreater () that accepts two numbers and prints the greater number.
# Input: 10 20 
# Output: 20 is greater
from ClientGreater import ChkGreater

def main():
    Num1 = int(input("Eneter first number: "))

    Num2 = int(input("Enter second number: "))

    ChkGreater(Num1,Num2)


if __name__ == "__main__":
    main()