def Square(value):
    Result = 0
    Result = value * value
    return Result

def main():
    a = int(input("Enter a number : "))
    Ans =Square(a)
    print(Ans)

if __name__ == "__main__":
    main()