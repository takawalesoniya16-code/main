#6.Write a lambda function which accepts one number and returns True if number is odd otherwise False.
is_odd = lambda x: x % 2 != 0

def main():
    number = int(input("Enter a number: "))
    result = is_odd(number)
    print(f"Is {number} odd : {result}")

if __name__ == "__main__":
    main()