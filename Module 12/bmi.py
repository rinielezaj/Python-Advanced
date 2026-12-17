from abc import ABC, abstractmethod


class Person(ABC):

    def __init__(self, name, age, weight, height) -> None:
        self.name = name.strip()
        self.age:int = age
        self._weight = weight
        self._height = height

    @property
    def weight(self) -> float:
        return self._weight

    @weight.setter
    def weight(self, value: float) -> None:
        if value <= 0:
            raise ValueError("Weight must be greater than 0 kg.")
        self._weight = float(value)

    @property
    def height(self) -> float:
        return self._height

    @height.setter
    def height(self, value: float) -> None:
        if value <= 0:
            raise ValueError("Height must be greater than 0 m.")
        self._height = float(value)

    @abstractmethod
    def calculate_bmi(self) -> float:
        pass

    @abstractmethod
    def get_bmi_category(self) -> str:
        pass

    def print_info(self) -> None:
        bmi = self.calculate_bmi()
        category = self.get_bmi_category()
        print("\nUser BMI stats")
        print(f"Name     : {self.name}")
        print(f"Age      : {self.age}")
        print(f"Group    : {self.__class__.__name__}")
        print(f"Weight   : {self.weight} kg")
        print(f"Height   : {self.height} m")
        print(f"BMI      : {bmi}")
        print(f"Category : {category}")

class Adult(Person):
    def __init__(self,name,age,weight,height):
        super().__init__(name,age,weight,height)

    def calculate_bmi(self) -> float:
        return self.weight / (self.height ** 2)

    def get_bmi_category(self) -> str:
        bmi = self.calculate_bmi()
        if bmi < 18.5:
            return "Underweight"
        elif bmi < 24.9:
            return "Normal weight"
        elif bmi < 29.9:
            return "Overweight"
        else:
            return "Obese"

class Child(Person):
    def __init__(self,name,age,weight,height):
        super().__init__(name,age,weight,height)

    def calculate_bmi(self) -> float:
        return (self.weight / (self.height ** 2)) * 1.3

    def get_bmi_category(self) -> str:
        bmi = self.calculate_bmi()
        if bmi < 14:
            return "Underweight"
        elif bmi < 18:
            return "Normal weight"
        elif bmi < 24:
            return "Overweight"
        else:
            return "Obese"

def create_person():
    name=input("Enter name: ").strip()
    age=int(input("Enter age: "))
    weight=float(input("Enter weight (kg): "))
    height=float(input("Enter height(m): "))

    if age < 18:
        return Child(name=name, age=age, weight=weight, height=height)
    return Adult(name=name, age=age, weight=weight, height=height)

def main() -> None:
    try:
        person = create_person()
        person.print_info()
    except ValueError as err:
        print(f"Input error: {err}")


if __name__ == "__main__":
    main()