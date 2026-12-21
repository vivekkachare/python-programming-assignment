def Reverse(num):
    start = 0
    end = len(num)-1
    while(start <=end):
        temp = num[start]
        num[start] = num[end]
        num[end] = temp
        
        start = start +1
        end = end - 1
    
    ans = "".join(num)
    return ans
    


def main():
    Input = list(input("Enter a number : "))
    Answer = Reverse(Input)
    print(Answer)
   

if __name__ == "__main__":
    main()