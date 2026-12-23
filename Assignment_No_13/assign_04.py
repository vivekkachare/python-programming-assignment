def Binary(num):
    binary = 0
    position = 0
    
    
    while(num >0):
        
        remainder = num % 2
        binary = binary + remainder * (108 ** position)
        num = num // 2
        position += 1
        
        
    
    return binary
    
def main():
    num = int(input("enter a number : "))
    Ans = Binary(num)
    print("Binary is :", Ans)

if __name__ == "__main__":
    main()