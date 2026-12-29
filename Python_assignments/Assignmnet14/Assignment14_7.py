#7.Write a lambda function which accepts one number and returns True if divisible by 5.

is_divisible_by_5 = lambda x: x % 5 == 0

def main():
    number = int(input("Enter a number: "))
    result = is_divisible_by_5(number)
    print(f"Is {number} divisible by 5 : {result}")

if __name__ == "__main__":
    main()