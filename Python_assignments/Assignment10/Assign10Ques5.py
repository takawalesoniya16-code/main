#5. Write a program which accepts one number and prints all odd numbers till that number.

def OddNum():
    Num = int(input("Enter the number : "))
    for i in range(1, Num + 1, 2):
        print(i, end =" ")

def main():
    OddNum()

if __name__ == "__main__":
    main()