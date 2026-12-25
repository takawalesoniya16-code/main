#3. Write a program which accepts one number and checks whether it is perfect number or not.
#  Input: 6 
# Output: Perfect Number

def Perfect_Num():
    num = int(input("Enter a number: "))
    sum = 0

    for i in range(1, num):
        if num % i == 0:
            sum += i

    if sum == num:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")   

def main():
    Perfect_Num()     

if __name__ == "__main__":
    main()
