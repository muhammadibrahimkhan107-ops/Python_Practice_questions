class Vector:
    def __init__(self , x,y,z):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self , other):
        result = Vector(self.x + other.x , self.y + other.y , self.z + other.z)
        return result

    def __mul__(self, other):
        result = (self.x * other.x + self.y * other.y + self.z * other.z)
        return result

    def __str__(self):
        return f"vector({self.x} , {self.y} , {self.z})"

Vector1 = Vector(2 , 4 , 7)    
Vector2 = Vector(6 , 1 , 3)    
Vector3 = Vector(5 , 8 , 9)    
        
print(Vector1 + Vector2)        
print(Vector1 * Vector2)

print(Vector2 + Vector3)        
print(Vector2 * Vector3)        

        