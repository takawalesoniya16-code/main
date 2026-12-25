#2. Write a program which accepts radius of circle and prints area of circle.

def Circle_Area():
    radius = float(input("Enter radius of circle: "))

    area = 3.14 * radius * radius

    print("Area of circle is: ", area)  

def main():
    Circle_Area()     

if __name__ == "__main__":
    main()
