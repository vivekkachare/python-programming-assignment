from functools import reduce

minimum = lambda a,b:min(a,b)

def main():
    Data = [1,2,3,4,5,6,7,8,9,10]
    result = reduce(minimum, Data)
    print(result)

if __name__ =="__main__":
    main()