from functools import reduce

l = [111 , 55 , 78 , 97 , 55]

def greater(a , b):
    if(a>b):
        return a
    return b

print(reduce(greater , l))