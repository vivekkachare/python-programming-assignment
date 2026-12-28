checkDivsible = lambda no : (no%5==0)

def main():
    num = int(input("enter a number : "))
    result = checkDivsible(num)
    print(result)

if __name__ =="__main__":
    main()
    