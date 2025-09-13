def powerof2(num):
    if num==0:
        return False
    elif num&(num-1)==0:
        return True
    else:
        return False
    
num=int(input("enter the number"))
print(f"{num} the power of 2={powerof2(num)}" )