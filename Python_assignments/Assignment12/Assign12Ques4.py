#4. Write a program which accepts one number and prints that many numbers starting from 
# 1. Input: 5 
# Output: 12345

def chk_Range_Num():

    number = int(input("Enter a number: "))

    for i in range(1, number + 1):
        print(i, end=' ')

    print(" ")  

def main():
    chk_Range_Num()

if __name__ == "__main__":
    main() 
