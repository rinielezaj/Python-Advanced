from Animal import Animal

class Cat(Animal):
    def __init__(self,age,weight,color,name):
        super().__init__(age,weight,color)
        self.name=name

    def meow(self):
        print('Cat meows')

    def scratch(self):
        print(f"{self.name} scratches")

    def lick(self):
        print('Cat licks')

    def jump(self):
        print('Cat jumps from any height')


cat1=Cat(1,10,'Orange','Milo')

print(cat1.eat())
cat1.lick()
print(cat1.weight)