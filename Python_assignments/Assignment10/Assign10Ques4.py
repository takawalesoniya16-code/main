#4. Write a program which accepts one number and prints all even numbers till that number. 
# Input: 10 
# Output: 
# 246810

def EvenNum():
    Num = int(input("Enetr the number : "))

    for i in range(2, Num + 1, 2):
        print(i, end=" ")

def main():
    EvenNum()

if __name__ == "__main__":
    main()