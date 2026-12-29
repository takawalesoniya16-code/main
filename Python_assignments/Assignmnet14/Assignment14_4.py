#4.Write a lambda function which accepts two numbers and returns minimum number.

minimum = lambda x, y: x if x < y else y

def main():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    result = minimum(num1, num2)
    print(f"The minimum of {num1} and {num2} is : {result}")

if __name__ == "__main__":
    main()