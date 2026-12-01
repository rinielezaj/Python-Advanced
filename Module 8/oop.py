#Object-oriented-programming fokusohet ne objektet me atributet(variables) dhe sjelljet(functions) e tyre
#Objektet do ruhen me te njejtat karakteristika edhe ne database

class Person:
    def __init__(self, name, age, gender, height, weight):
        self.name:str=name
        self.age:int=age
        self.gender:str=gender
        self.height:float=height
        self.weight:float=weight

    def walk(self):
        print('A person can walk with a velocity of approximately 5km/h!')

    def eat(self):
        print('A person should eat three times a day!')
        self.weight+=0.5

    def sleep(self):
        print('A person should sleep about 8 hours a day with lights off!')
        self.height+=0.05


p1=Person('Drin',14,'Male',1.75,55.0)
p1.walk()
print(p1.weight)
p1.eat()
print(p1.weight)

p2=Person('Rini',18,'Male',1.80,65)
p2.sleep()
print(p2.height)

