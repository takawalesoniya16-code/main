#1. Write a program which accepts length and width of rectangle and prints area.

def Rectangle_Area():
    length = float(input("Enter length of rectangle: "))
    width = float(input("Enter width of rectangle: "))

    area = length * width

    print("Area of rectangle is: ", area)

def main():
    Rectangle_Area()     

if __name__ == "__main__":
    main()