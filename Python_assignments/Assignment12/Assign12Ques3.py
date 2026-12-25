#3. Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.

def chk_Arithmatic_Oper():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    addition = num1 + num2
    subtraction = num1 - num2
    multiplication = num1 * num2
    division = num1 / num2  
    
    if num2 != 0:
        division = num1 / num2 
    else:
        division = "Undefined (division by zero)"

    print("Addition:", addition)
    print("Subtraction:", subtraction)
    print("Multiplication:", multiplication)
    print("Division:", division)

def main():
    chk_Arithmatic_Oper()

if __name__ == "__main__":
    main() 