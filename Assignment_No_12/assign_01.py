def Vowel(char):
    Data = ["a","e","i","o","u"]
    
    for i in range(0,len(Data),1):
        if(Data[i] == char):
            return True
        
    return False
    
def main():
    ch = input("Enter a character : ").lower()
    
    Ans = Vowel(ch)
    
    if(Ans == True):
        print("It is Vowel")
    else:
        print("It is not Vowel")
     
    
    
  
    
if __name__ =="__main__":
    main()