maximum = lambda a,b : a if a>b else b

def main():
    num1 = int(input("enter a first number : "))
    num2 = int(input("enter a second number : "))
    
    result = maximum(num1,num2)
    print(result)
    
    
if __name__ =="__main__":
    main()
    