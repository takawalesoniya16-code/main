# 7. Write a lambda function using filter() which accepts a list of strings and
#  returns a list of strings having length greater than 5.

long_strings = lambda lst: list(filter(lambda x: len(x) > 5, lst))

def main():
    strings = ["apple", "banana", "cherry", "strawberry", "kiwi"]
    result = long_strings(strings)
    print("Original list:", strings)
    print("Strings with length greater than 5:", result)

if __name__ == "__main__":
    main()
