#3.Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.

odd_numbers = lambda lst: list(filter(lambda x: x % 2 != 0, lst))

def main():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    result = odd_numbers(numbers)
    print("Original list:", numbers)
    print("List of odd numbers:", result)

if __name__ == "__main__":
    main()