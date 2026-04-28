Balance = int(input("Balance : "))
withdrawal = int(input("withdraw : "))

if withdrawal > (Balance - 1000):
    print(" Transaction Failed: Minimum balance voidated")
elif withdrawal<0:
    print("Invalid Amount") 


    

    
    
        