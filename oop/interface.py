# Example of an interface in Python
from abc import ABC, abstractmethod

# Defining the interface
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass
    
    # We can also give implementations directly for methods that will be default in base class
    # We don't need to implement this in our actual class
    def turnoff(self):
        print("Turning off ...")

# The Car class implements the vehicle interface
class Car(Vehicle):
    def start(self):
        print("Car is starting")
    
    def stop(self):
        print("Car is stopping")


# Example of multiple inheritance in Python
class Flyable(ABC):
    @abstractmethod
    def fly(self):
        pass

class Drivable(ABC):
    @abstractmethod
    def drive(self):
        pass

# If you implement 2 different interface you have to implement the methods in both
class HybridVehicle(Flyable, Drivable):
    def fly(self):
        print("Flying...")
    
    def drive(self):
        print("Driving...")
    

if __name__ == '__main__':
    car = Car()
    car.start()
    car.stop()
    car.turnoff()

    hv = HybridVehicle()
    hv.fly()
    hv.drive()