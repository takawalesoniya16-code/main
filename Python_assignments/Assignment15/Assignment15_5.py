# 5. Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.


from functools import reduce


maximum = lambda lst: reduce(lambda x, y: x if x > y else y, lst)

def main():
    numbers = [1, 2, 3, 4, 5]
    result = maximum(numbers)
    print("Original list:", numbers)
    print("Maximum element:", result)

if __name__ == "__main__":
    main()