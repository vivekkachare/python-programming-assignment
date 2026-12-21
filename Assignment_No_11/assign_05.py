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
    Input = input("Enter a number : ")
    Answer = Reverse(list(Input))
    if(Input != Answer):
        print(" not a palindrome")
    else:
        print("palindrome")
   

if __name__ == "__main__":
    main()