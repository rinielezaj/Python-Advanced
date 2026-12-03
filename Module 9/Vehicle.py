class Vehicle:
    def __init__(self,color,prod_year,brand):
        self.color=color
        self.prod_year=prod_year
        self.brand=brand

    def accelerate(self):
        return f"{self.brand} - Moves forward"


class ElectricCar(Vehicle):
    def __init__(self, color, prod_year, brand,battery_capacity):
        super().__init__(color, prod_year, brand)
        self.battery_capacity=battery_capacity

    def accelerate(self):
        print(f"{super().accelerate()}, powered by battery")

class SUV(Vehicle):
    def __init__(self, color, prod_year, brand,is_4x4):
        super().__init__(color, prod_year, brand)
        self.is_4x4=is_4x4

    def accelerate(self):
        print(f"{super().accelerate()}, powered by diesel engine")

s1=SUV('Black',2020,'BMW',True)
s2=ElectricCar('White',2025,'Tesla','60kWh')
v1=Vehicle('Red',2015,'VW')

print(v1.accelerate())
s1.accelerate()
s2.accelerate()