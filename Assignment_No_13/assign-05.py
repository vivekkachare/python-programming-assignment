def Grade(marks):
    if marks>=75:
        return "Destinction"
    elif marks>=60:
        return "First class"
    elif marks>=50:
        return "Second class"
    else:
        return "Fail"

def main():
    marks = int(input("enter marks : "))
    Ans =Grade(marks)
    print(Ans)
    
if __name__ == "__main__":
    main()
    