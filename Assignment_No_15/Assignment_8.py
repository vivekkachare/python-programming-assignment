Divisible = lambda no: (no % 5 == 0) and (no % 3 == 0)

def main():
    Data = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45]
    FData = list(filter(Divisible, Data))
    print(FData)

if __name__ == "__main__":
    main()