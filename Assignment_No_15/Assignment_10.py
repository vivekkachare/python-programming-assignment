from functools import reduce

def CountEven(no):
    return no % 2 == 0


def count(a, b):
    return a + 1


def main():
    Data = [1,2,3,4,5,6,7,8,9,10]

    FData = list(filter(CountEven, Data))

    Rdata = reduce(count, FData, 0)

    print("Even numbers:", FData)
    print("Total even numbers:", Rdata)


if __name__ == "__main__":
    main()