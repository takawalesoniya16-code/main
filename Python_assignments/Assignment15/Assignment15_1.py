#1.Write a lambda function using map() which accepts a list of numbers and returns a list of squares each number.

squares = lambda lst: list(map(lambda x: x**2, lst))

def main():
    numbers = [1, 2, 3, 4, 5]
    result = squares(numbers)
    print("Original list:", numbers)
    print("List of squares:", result)

if __name__ == "__main__":
    main()  