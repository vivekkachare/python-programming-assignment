def Factor(digit):
    Data = []
    for i in range(1,digit+1,1):
        if(digit%i==0):
            str(Data.append(i))
    
    return Data
    


def main():
    number = int(input("Enter a number :"))
    Ans =  Factor(number)
  
    numeric = " ".join(map(str, Ans))
    
    print("Factors of Digit :" , numeric)



if __name__ =="__main__":
    main()