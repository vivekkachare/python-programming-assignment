

from functools import reduce

maximum = lambda a,b:max(a,b)

def main():
    Data = [1,2,3,4,5,6,7,8,9,10]
    result = reduce(maximum, Data)
    print(result)

if __name__ =="__main__":
    main()