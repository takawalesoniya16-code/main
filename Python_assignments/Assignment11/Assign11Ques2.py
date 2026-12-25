#2. Write a program which accepts one number and prints count of digits in that number. 
# Input: 7521 Output: 4

def chkCount():
    number = int(input("Enter a number: "))
    count = 0

    while number > 0:
        number = number // 10
        count = count + 1

    print(count)

def main():
    chkCount()

if __name__ == "__main__":
    main()