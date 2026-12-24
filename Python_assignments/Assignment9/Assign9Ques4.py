#4. Write a program which accepts one number and prints cube of that number.

def Cube():
    Num = int(input("Enetr the number: "))
    cubeRes = Num ** 3
    print("Cube is: ",cubeRes)

def main():
    Cube()

if __name__  == "__main__":
    main()