class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def calculate_area(self):
        return self.length*self.width

    def calculate_perimeter(self):
        return 2*(self.length + self.width)


r1=Rectangle(13,8)
print(r1.calculate_perimeter())
r1.width=10 #Reassignments are allowed
print(r1.calculate_area())

class Triangle:
    def __init__(self,base,height,a,c):
        self.base=base
        self.height=height
        self.a=a
        self.c=c

    def calculate_area(self):
        return (self.base*self.height)/2

    def calculate_perimeter(self):
        return self.base + self.a + self.c


t1=Triangle(5,4,3,2)
print(t1.calculate_perimeter())
print(t1.calculate_area())