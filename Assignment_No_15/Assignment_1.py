square = lambda x: x ** 2

def main():
    Data = [1,2,3,4,5,6,7,8,9,10]
  
    result = list(map(square, Data))
    print(result);

if __name__ =="__main__":
    main()