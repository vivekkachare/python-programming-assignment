def Factorial(num):
    if num == 0:
        return 1
    else:
        return num * Factorial(num-1)

def main():
    a = int(input("Enter a number : "))
    Ans = Factorial(a)
    print(Ans)

if __name__ == "__main__":
    main()