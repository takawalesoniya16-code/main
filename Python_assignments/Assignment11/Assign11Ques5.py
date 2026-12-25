#5. Write a program which accepts one number and checks whether it is palindrome or not.
#  Input: 121
# Output: Palindrome

def chk_Palindrome():

    number = int(input("Enter a number: "))
    original_number = number
    rev_num = 0

    while number > 0:
        digit = number % 10
        rev_num = rev_num * 10 + digit
        number = number // 10

    if original_number == rev_num:
        print("Palindrome")
    else:
        print("Not Palindrome")         
    

def main():
    chk_Palindrome()

if __name__ == "__main__":
    main()  