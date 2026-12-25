#4. Write a program which accepts one number and prints reverse of that number.
# Input: 123
#  Output: 321

def reverse_number():
    number = int(input("Enter a number: "))
    rev_num = 0

    while number > 0:
        digit = number % 10
        rev_num = rev_num * 10 + digit
        number = number // 10

    print(rev_num)

def main():
    reverse_number()

if __name__ == "__main__":
    main()
