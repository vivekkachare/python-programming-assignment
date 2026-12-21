def Addition(values):
    Sum = 0
     
    for i in range(0,len(values),1):
        Sum = Sum + int(values[i])
        
    return Sum
        
        
def main():
    num = input("Enter a number : ")
    strTolst= list(num)
    
    Ans = Addition(strTolst)
    
    print("Sum of digits :" , Ans)
    

if __name__ == "__main__":
    main()