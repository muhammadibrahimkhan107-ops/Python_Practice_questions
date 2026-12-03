
# This is to  remove an individual word from the list

# def remove(l , word):
#     for item in l:
#         l.remove(word)
#         return l

# l = ["Ibrahim" , "Khan" , "an"]
# print(remove(l ,"an"))    

# This is to remove all the corresponding word from the list.

def remove(l , word):
    n = []
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
    return n

l = ["Ibrahim" , "Khan" , "an"]
print(remove(l ,"an"))