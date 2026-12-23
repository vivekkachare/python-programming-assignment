def Perfect(num):
    sum =0 
    for i in range(1,num+1,1):
        if(num % i) == 0:
            if (i!=num):
               sum = sum+i
    
    return sum

def main():
    num = int(input("enter a number : "))
    Ans =Perfect(num)
    if Ans == num:
        print("Perfect number")
    else:
        print("Not perfect number")

if __name__ == "__main__":
    main()