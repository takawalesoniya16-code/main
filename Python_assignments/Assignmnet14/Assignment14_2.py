#2.Write a lambda function which accepts one number and returns cube of that number.

cube = lambda x: x ** 3 

def main():
    number = int(input("Enter a number: "))
    result = cube(number)
    print(f"The cube of {number} is {result}")

if __name__ == "__main__":
    main()