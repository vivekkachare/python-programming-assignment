largest = lambda a,b,c : a if a>b and a>c else b if b>c else c

def main():

    num1= int(input("enter a number : "))
    num2 = int(input("enter a number : "))
    num3 = int(input("enter a number : "))
    result =largest(num1,num2,num3)
    print(result)

if __name__ =="__main__":
    main()
    