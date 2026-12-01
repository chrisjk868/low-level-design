from enum import Enum
from abc import ABC, abstractmethod

# Supported Vehicle types as an enumeration
class VehicleTypes(Enum):
    CARS = 0
    MOTORCYCLES = 1
    TRUCKS = 2

# Abstract base class for different Vehicles
class Vehicle(ABC):
    def __init__(self, id: int, vehicle_type: VehicleTypes):
        self.__id = id
        self.vehicle_type = vehicle_type
    
    def get_id(self):
        return self.__id

class Car(Vehicle):
    def __init__(self, id):
        super().__init__(id, vehicle_type=VehicleTypes.CARS)

class Motorcycle(Vehicle):
    def __init__(self, id):
        super().__init__(id, vehicle_type=VehicleTypes.MOTORCYCLES)

class Truck(Vehicle):
    def __init__(self, id):
        super().__init__(id, vehicle_type=VehicleTypes.TRUCKS)

class ParkingSpot:
    def __init__(self, vehicle_type, vehicle=None):
        self.vehicle = vehicle
        self.vehicle_type: VehicleTypes = vehicle_type
        self.taken = False


# Level of ParkingSpot
# Keeps track of all ParkingSpots
# Keeps track of total open slots for each vehicle type
class Level:
    def __init__(self):
        # Keeps tack of total spots on current level for each vehicle type
        self.total_spots = {VehicleTypes.CARS: 0,
                            VehicleTypes.MOTORCYCLES: 0,
                            VehicleTypes.TRUCKS: 0}
        self.parking_spots = dict() # Mapping of spot number to spot
        self.parking_id = 0

    def add_spot(self, parking_spot):
        self.parking_spots[self.parking_id] = parking_spot
        self.total_spots[parking_spot.vehicle_type] += 1
        self.parking_id += 1
    
    def park(self, vehicle: Vehicle):
        # First get the vehicle type and if there are spaces open we can park that vehicle to a spot
        if self.total_spots[vehicle.vehicle_type] <= 0:
            return (None, None)
        # If a slot for vehicle exists find first open slot and park it there
        for slot_num, slot in self.parking_spots.items():
            if not slot.taken and slot.vehicle_type == vehicle.vehicle_type:
                self.total_spots[slot.vehicle_type] -= 1
                slot.vehicle = vehicle
                slot.taken = True
                return (slot_num, vehicle.get_id())
        return (None, None)
        
    
    def leave(self, vehicle: Vehicle):
        for slot_num, slot in self.parking_spots.items():
            if slot.vehicle and (slot.vehicle.get_id() == vehicle.get_id()):
                slot.vehicle = None
                slot.taken = False
                self.total_spots[slot.vehicle_type] += 1
                return True
        return False


# Singleton class that keeps track of multiple Levels
# park vehicle to Level
# unpark vehicle from Level
# Keeps track of total open slots for each level
class ParkingLot(Enum):

    PARKING_LOT = 0

    def __init__(self, _):
        self.levels = dict() # Mapping of level number to Level
        self.level_id = 0

    def add_level(self, level: Level):
        self.levels[self.level_id] = level
        self.level_id += 1

    def park(self, vehicle: Vehicle):
        # Find an available parking spot and park the vehicle there
        for level_num, level in self.levels.items():
            if level.total_spots[vehicle.vehicle_type] > 0:
                slot_num, vehicle_id = level.park(vehicle)
                if slot_num != None and vehicle_id != None:
                    return True
        return False
            
    def leave(self, vehicle: Vehicle):
        # For the given vehicle find it in the level and allow it to exit the slot
        for level_num, level in self.levels.items():
            if level.leave(vehicle):
                return True
        return False

    def view_open_spots(self):
        print(f'========================================================================================================================')
        for level_id, level in self.levels.items():    
            print(f'Level {level_id} open slots: {level.total_spots}')
        print(f'========================================================================================================================')
    
    @classmethod
    def get_instance(cls):
        return cls.PARKING_LOT

if __name__ == '__main__':
    parking_lot = ParkingLot.get_instance()
    num_levels = 2
    num_spots = 2
    num_cars = 4

    # Spots
    spots = [[ParkingSpot(VehicleTypes.CARS) for _ in range(num_spots)] for _ in range(num_levels)]

    # Levels
    levels = [Level() for _ in range(num_levels)]

    # add spots to levels
    for i, level in enumerate(levels):
        for spot in spots[i]:
            level.add_spot(spot)    
        # add levels to ParkingLot
        parking_lot.add_level(level)

    # Cars 
    cars = [Car(i) for i in range(num_cars)]

    # Park cars
    for car in cars:
        parking_lot.park(car)

    parking_lot.view_open_spots()

    # Make an existing car leave
    print(f"Car with id {cars[0].get_id()} left: {parking_lot.leave(cars[0])}")
    print(f"Car with id {cars[1].get_id()} left: {parking_lot.leave(cars[1])}")

    parking_lot.view_open_spots()

    last_car = Car(4)
    print(f"Car with id {last_car.get_id()} parked: {parking_lot.park(last_car)}")

    parking_lot.view_open_spots()

    truck = Truck(0)
    print(f"Truck with id {truck.get_id()} parked: {parking_lot.park(truck)}")