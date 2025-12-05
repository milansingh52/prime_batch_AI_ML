'''
| Concept: Inheritance
Q5. Create a base class Vehicle with attributes like brand and model.
Create two subclasses Car and Bike that add extra attributes - seats (in Car) & engine_cc (in Bike).
'''
# base class
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_info(self):
        print(f"Brand = {self.brand}")
        print(f"Model = {self.model}")

# subclass car
class Car(Vehicle):
    def __init__(self, brand, model, seats):
        super().__init__(brand, model)
        self.seats = seats
    
    def display_info(self):
        super().display_info()
        print(f"Seats = {self.seats}")

# subclass Bike
class Bike(Vehicle):
    def __init__(self, brand, model, engine_cc):
        super().__init__(brand, model)
        self.engine_cc = engine_cc
    
    def display_info(self):
        super().display_info()
        print(f"Engine = {self.engine_cc}")

c1 = Car("Toyota", "Corolla", 5)
c1.display_info()

b1 = Bike("Yamaha", "R15", 155)
b1.display_info()