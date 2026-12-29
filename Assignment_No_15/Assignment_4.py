

from functools import reduce


Addition = lambda a,b:a+b

def main():
    Data = [1,2,3,4,5,6,7,8,9,10]
    result = reduce(Addition, Data)
    print(result)

if __name__ =="__main__":
    main()