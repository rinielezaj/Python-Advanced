class Animal:
    def __init__(self,age,weight,color):
        self.age=age
        self.weight=weight
        self.color=color

    def eat(self):
        self.weight+=0.5
        return 'An animal can eat!'