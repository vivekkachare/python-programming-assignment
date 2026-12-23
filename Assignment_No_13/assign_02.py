def CircleArea(radius ,pi=3.14):
    result = pi * radius * radius
    
    return result

def main():
    r = int(input("enter a radius : "))
    Ans =CircleArea(r)
    print("Area of circle :", Ans)
    
    
if __name__ == "__main__":
    main()