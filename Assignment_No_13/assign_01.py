def Area(length, width):
    return length * width

def main():
    length = int(input("Enter the length of rectangle : "))
    width = int(input("Enter the width of rectangle : "))
    
    Ans = Area(length, width)
    print("Area of rectangle is : ", Ans)


if __name__ == "__main__":
    main()