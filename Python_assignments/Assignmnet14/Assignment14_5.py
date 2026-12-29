#5.Write a lambda function which accepts one number and returns True if number is even otherwise False.
is_even = lambda x: x % 2 == 0

def main():
    number = int(input("Enter a number: "))
    result = is_even(number)
    print(f"Is {number} even : {result}")

if __name__ == "__main__":
    main()