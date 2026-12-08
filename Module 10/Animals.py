class Animal:
    def __init__(self, name, age, species):
        self.name = name
        self.age = age
        self.species = species

    def make_sound(self):
        return f"{self.name} ({self.species}) - Makes a sound"


class Dog(Animal):
    def __init__(self, name, age, species, breed):
        super().__init__(name, age, species)
        self.breed = breed

    def make_sound(self):
        return f"{super().make_sound()}, barks: Woof! ({self.breed})"

class Bird(Animal):
    def __init__(self, name, age, species, can_fly):
        super().__init__(name, age,species)
        self.can_fly = can_fly

    def make_sound(self):
        return f"{super().make_sound()}, chirps: Tweet!"

a1 = Dog('Rex', 4, 'Canine', 'Golden Retriever')
a2 = Bird('Coco', 2, 'Canary', True)
a3 = Animal('Milo', 3, 'Unknown')


print(a1.make_sound())
print(a2.make_sound())
print(a3.make_sound())


