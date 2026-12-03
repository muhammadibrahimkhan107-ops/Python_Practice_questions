def Divisible(n):
    if(n%5 == 0):
        return True
    return False

a = [25 , 65 , 73929832 , 98 , 64560 , 55]
f= list(filter(Divisible , a))
print(f) 