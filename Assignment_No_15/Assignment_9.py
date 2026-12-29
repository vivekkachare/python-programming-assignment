from functools import reduce

multiplication = lambda a,b:a*b

def main():
    Data = [1,2,3,4,5,6,7,8,9,10]
    FData = reduce(multiplication, Data)
    print(FData)

if __name__ == "__main__":
    main()