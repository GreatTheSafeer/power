def isPoweroftime(x):
    if(x==0):
        return False
    
    else:
        while(x%2==0):
            x/=2

        return(x==1)
x=int(input("enter your number"))
print(f"{x} the power of 2={isPoweroftime(x)}")