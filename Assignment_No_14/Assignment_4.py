minimum = lambda a,b : b if a>b else a

def main():
    num1 = int(input("enter a first number : "))
    num2 = int(input("enter a second number : "))
    
    result = minimum(num1,num2)
    print(result)
    
    
if __name__ =="__main__":
    main()
    