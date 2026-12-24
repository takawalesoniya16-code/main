#1. Write a program which accepts one number and prints multiplication table of that number. 
# Input: 4 
# Output:
#  48 12 16 20 24 25 32 36 40

def Mult_table(num):
    for i in range(1, 11):
        print(num * i, end=" ")
    print()


def main():
    n = int(input("Enter a number: "))
    Mult_table(n)


if __name__ == "__main__":
    main()