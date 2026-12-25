#2. Write a program which accepts one number and prints its factors.
# Input: 12
#  Output: 1234 6 12

def chkFactors():
    number = int(input("Enter a number: "))
    print("Factors of", number, "are:")
    for i in range(1, number + 1):
        if number % i == 0:
            print(i, end=' ')
    print(" ")  # For a new line after printing factors    

def main():
    chkFactors()    

if __name__ == "__main__":
    main() 