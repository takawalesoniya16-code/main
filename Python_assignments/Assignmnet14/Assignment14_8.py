#8.Write a lambda function which accepts two numbers and returns addition.

addition = lambda x, y: x + y

def main():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    result = addition(num1, num2)
    print(f"The Addition is : {result}")

if __name__ == "__main__":
    main()