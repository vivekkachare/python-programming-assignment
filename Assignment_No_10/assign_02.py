def SumNaturalNum(num):
    Sum = 0
    i = 0
    while(i <= num):
        Sum = Sum + i
        i = i+1
        
    return Sum    

def main():
    a = int(input("Enter a number : "))
    Ans = SumNaturalNum(a)
    print(Ans)
    
if __name__ == "__main__":
    main()