class Trapezoid:
    def __init__(self,bases,legs,height,a,b,c,d):
        self.bases=bases
        self.legs=legs
        self.height=height
        self.a=a
        self.b=b
        self.c=c
        self.d=d

    def calculate_area(self):
        return (self.bases + self.legs)/2 + self.height

    def calculate_perimeter(self):
        return self.a + self.b + self.c + self.d

trap1=Trapezoid(5,4,3,5,4,4,4)
print(trap1.calculate_area())
print(trap1.calculate_perimeter())