#5. Write a program which accepts one number and checks whether it is divisible by 3 and 5 
# Input: 15 
# Output: Divisible by 3 and 5

def divisionOdd():
    Num = int(input("Please enetr the number: "))

    if Num % 3 == 0 and Num % 5 == 0:
        print("Divisible by 3 and 5")
    else:
        print("Not Divisible by 3 and 5")
    

def main():
    divisionOdd()

if __name__ == "__main__":
    main()