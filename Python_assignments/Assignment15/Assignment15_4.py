#4. Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.

from functools import reduce    

addition = lambda lst: reduce(lambda x, y: x + y, lst)

def main():
    numbers = [1, 2, 3, 4, 5]
    result = addition(numbers)
    print("Original list:", numbers)
    print("Addition of all elements:", result)  

if __name__ == "__main__":
    main()