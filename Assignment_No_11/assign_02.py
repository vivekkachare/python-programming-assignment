def Count(value):
    sum = 0
    for i in range(0,len(value),1): 
       sum =  sum+1
    return sum

def main():
   
    number = input("enter a number :")

    Ans = Count(number)
    print("total count of digit is :", Ans)
   
if __name__ =="__main__":
    main()