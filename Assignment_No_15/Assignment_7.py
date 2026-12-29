Greater = lambda no: len(no) > 5

def main():
    Data = ["jay", "kumar", "singh", "is", "Vivek", "boy", "Marvellous"]
    fData = list(filter(Greater,Data))
    print(fData)

if __name__ == "__main__":
    main()