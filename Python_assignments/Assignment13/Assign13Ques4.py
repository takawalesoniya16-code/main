#4. Write a program which accepts one number and prints binary equivalent.

def Binary_Equivalent():
    num = int(input("Enter a non-negative integer: "))

    if num < 0:
      print("Please enter a non-negative integer.")
    elif num == 0:
      print("Binary equivalent: 0")
    else:
       original = num
    binary = ""

    while num > 0:
        remainder = num % 2
        binary = str(remainder) + binary
        num = num // 2

    print(f"Binary equivalent of {original} is {binary}")

def main():
    Binary_Equivalent()     

if __name__ == "__main__":
    main()
