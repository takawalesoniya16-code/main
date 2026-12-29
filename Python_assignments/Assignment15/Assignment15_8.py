# 8. Write a lambda function using filter() which accepts a list of numbers and 
# returns a list of numbers divisible by both 3 and 5.

divisible_by_3_and_5 = lambda lst: list(filter(lambda x: x % 3 == 0 and x % 5 == 0, lst))

def main():
    numbers = [15, 20, 25, 30, 35, 40, 45, 50]
    result = divisible_by_3_and_5(numbers)
    print("Original list:", numbers)
    print("Numbers divisible by both 3 and 5:", result)

if __name__ == "__main__":
    main()
