class Vector:
    def __init__(self , l):
        self.l = l

    def __len__(self):
        return len(self.l)


Vector1 = Vector([2 , 4 , 7])   
print(len(Vector1))   
        
      