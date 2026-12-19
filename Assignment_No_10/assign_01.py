def MultiTable(num):
    for i in range(1 ,11, 1):
        Ans = num* i
        print(Ans)
    
        
def main():
    a = int(input("Enter a number : "))
    MultiTable(a)
    
    
if __name__ == "__main__":
    main()