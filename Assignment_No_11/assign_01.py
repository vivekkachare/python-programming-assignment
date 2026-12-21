def Prime(value):
    if(value <=1):
        return False
    
    for i in range(2,value):
        if(value % i == 0):
            return False
            
    return True
   
def main():
    num = int(input("Enter a number : "))
    Ans =  Prime(num)
    
    if (Ans == True):
        print("prime number")
    else:
        print("not prime")
        
    
if __name__ =="__main__":
    main()