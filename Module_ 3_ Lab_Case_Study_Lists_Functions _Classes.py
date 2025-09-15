#app to identify Vehicle
class Vehicle:
    def __init__(self, Vehicle_type):
        self.Vehicle_type = Vehicle_type

#Autmobile subclass
class Automobile(Vehicle):
    def __init__(self, vehicle_type, year, make, model, doors, roof):
        super().__init__(vehicle_type)
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof

    def display_info(self):
        print(f"Vehicle Information:")
        print(f"Type: {self.Vehicle_type}")
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")
        print(f"Doors: {self.doors}")
        print(f"Roof: {self.roof}")
#app to identify Car
def main():
    print("Help us Idetifiy your vehicle:")
    Vehicle_type = input("Enter the type of vehicle: (Car): ")
    make = input("Enter the make of the vehicle:")
    model = input("Enter the model of the vehicle: ")
    year = input("Enter the year of the vehicle: ")
    doors = input("Enter the number of doors (2 or 4): ")
    roof = input("Enter the type of roof (Sunroof):")

    car = Automobile(Vehicle_type, year, make, model, doors, roof)
    car.display_info()

if __name__ == "__main__":
    main()