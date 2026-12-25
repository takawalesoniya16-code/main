#1. Write a program which accepts one number and checks whether it is prime or not.
#  Input: 11
#  Output: Prime Number


def chkPrime():
    number = int(input("Enter a number: "))
    count  = 0

    for i in range(1, number + 1):
        if number % i == 0:
            count = count + 1

    if count == 2:
        print("Prime Number")
    else:
        print("Not Prime")

def main():
    chkPrime()  

if __name__ == "__main__":
    main()