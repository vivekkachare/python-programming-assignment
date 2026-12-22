def  Digits(value):
   Data = []
   for i in range(1,value+1 ,1):
       Data.append(i)
       
   return Data

def main():
    num = int(input("enter a number : "))
    Ans = Digits(num)
    Ans1 = " ".join(map(str, Ans))
    print("Digits are : ", Ans1)
    
    
if __name__ == "__main__":
    main()