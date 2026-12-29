#9. Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.

from functools import reduce

product = lambda lst: reduce(lambda x, y: x * y, lst)

def main():
    numbers = [1, 2, 3, 4, 5]
    result = product(numbers)
    print("Original list:", numbers)
    print("Product of all elements:", result)   

if __name__ == "__main__":
    main()