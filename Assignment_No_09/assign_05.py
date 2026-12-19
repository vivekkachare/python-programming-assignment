def chkDivisible(num):
    if(num%3 == 0)and (num% 5 ==0):
        print("number is Divisible by 3 and 5")
    else:
        print("not Divisible by 3 and 5")

def main():
    num = int(input("Enter a number: "))
    chkDivisible(num)

if __name__ == "__main__":
    main()