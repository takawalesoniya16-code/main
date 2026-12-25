#5. Write a program which accepts one number and prints that many numbers in reverse order.
# Input: 5 
# Output: 54321

def Reverse_Num_Range():

    number = int(input("Enter a number: "))

    for i in range(number, 0, -1):
        print(i, end=' ')
    print(" ")  

def main():
    Reverse_Num_Range()

if __name__ == "__main__":
    main() 