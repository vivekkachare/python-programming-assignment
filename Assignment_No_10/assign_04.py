def Even(num):
    i = 1
    while(i <= num):
        if (i % 2) == 0:
          print(i)
        i += 1
          

def main():
    a = int(input("Enter a number : "))
    Even(a)
   

if __name__ == "__main__":
    main()