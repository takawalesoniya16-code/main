#9.Write a lambda function which accepts two numbers and returns multiplication.

multiplication = lambda x, y: x * y 

def main():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    result = multiplication(num1, num2)
    print(f"The Multiplication is : {result}")

if __name__ == "__main__":
    main()