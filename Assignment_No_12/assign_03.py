def Add(num1,num2):
    return num1 + num2

def Sub(num1,num2):
    return num1 - num2

def Multi(num1,num2):
    return num1 * num2

def Div(num1,num2):
    
    if (num2 !=0):
        return num1 / num2
    else :
        return -1

    
def main():
    No1 = int(input("Enter a first number : "))
    No2 = int(input("Enter a Second number : "))
    
    Addition = Add(No1,No2)
    Subtraction = Sub(No1,No2)
    Multiplication = Multi(No1,No2)
    Divison = Div(No1,No2)
    
    print("Addition is :" , Addition)
    print("Subtraction is : " , Subtraction)
    print("Multiplication is :" ,Multiplication)
    print("Division is :" , Divison)


if __name__ == "__main__":
    main()