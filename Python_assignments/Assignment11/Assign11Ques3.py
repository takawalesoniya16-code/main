#3. Write a program which accepts one number and prints sum of digits. 
# Input: 123 Output: 6

def Sum_of_digits():
    number = int(input("Enter a number: "))
    total = 0

    while number > 0:
        digit = number % 10
        total = total + digit
        number = number // 10

    print(total)

def main():
    Sum_of_digits() 

if __name__ == "__main__":
    main()