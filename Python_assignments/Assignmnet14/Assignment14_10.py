#10.Write a lambda function which accepts three numbers and returns largest number.

largest = lambda x, y, z: max(x, y, z)

def main():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    num3 = int(input("Enter the third number: "))
    result = largest(num1, num2, num3)
    print(f"The largest number is : {result}")

if __name__ == "__main__":
    main()


