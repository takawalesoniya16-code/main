#3. Write a program which accepts one number and prints square of that number.
# Input: 5 
# Output: 25

def Square():
    Num = int(input("Please enter number: "))
    Result = Num * Num
    print("Square is:",Result)

def main():
    Square()

if __name__ =="__main__":
    main()