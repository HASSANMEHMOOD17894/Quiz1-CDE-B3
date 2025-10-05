class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def start_engine(self):
        print(self.make + " " + self.model + " engine started.")

    def stop_engine(self):
        print(self.make + " " + self.model + " engine stopped.")

    def display_info(self):
        print("Vehicle:", self.year, self.make, self.model)

class Car(Vehicle):
    def __init__(self, make, model, year, doors):
        Vehicle.__init__(self, make, model, year)   
        self.doors = doors

    def display_info(self):
        Vehicle.display_info(self)                  
        print("Car has", self.doors, "doors.")

class Truck(Vehicle):
    def __init__(self, make, model, year, cargo_capacity):
        Vehicle.__init__(self, make, model, year)   
        self.cargo_capacity = cargo_capacity

    def display_info(self):
        Vehicle.display_info(self)                  
        print("Truck cargo capacity:", self.cargo_capacity, "tons.")

class Motorcycle(Vehicle):
    def __init__(self, make, model, year, drive_type):
        Vehicle.__init__(self, make, model, year)   
        self.drive_type = drive_type

    def display_info(self):
        Vehicle.display_info(self)                  
        print("Motorcycle drive type:", self.drive_type)

car = Car("Toyota", "Corolla", 2020, 4)
truck = Truck("Volvo", "FH16", 2019, 25)
motorcycle = Motorcycle("Yamaha", "R1", 2021, "Chain Drive")
print("\n--- Car Info ---")
car.display_info()
car.start_engine()
car.stop_engine()
print("\n--- Truck Info ---")
truck.display_info()
truck.start_engine()
print("\n--- Motorcycle Info ---")
motorcycle.display_info()
motorcycle.start_engine()
