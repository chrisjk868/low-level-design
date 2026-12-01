# We can either use default arguments or *args to overload methods in Python
# Compile time polymorphism
# Method overloading
def add(a, b, c=0, *args):
    if a and b and not c and not args:
        print('First version called')
    elif a and b and c and not args:
        print('Second version called')
    else:
        print('Third version called')
    return a + b + c + sum(args)

# Run time polymorphism
# Method overriding
class PaymentSystem():
    def __init__(self):
        pass

    def pay(self, amount): # Method to override
        pass

class CreditCard(PaymentSystem):
    def __init__(self):
        super().__init__()
    
    def pay(self, amount):
        print(f'Credit Card paid: {amount}')

class DebitCard(PaymentSystem):
    def __init__(self):
        super().__init__()
    
    def pay(self, amount):
        print(f'Debit card paid: {amount}')

# Duck Typing
class Car():
    def start(self):
        print('Car starting')

class Plane():
    def start(self):
        print('Plane starting')

# Polymorphic function which allows for dependency injection
def start_vehicles(vehicle):
    vehicle.start()


if __name__ == '__main__':
    print(f'(1, 2): {add(1, 2)}')
    print(f'(1, 2, 3): {add(1, 2, 3)}')
    print(f'(1, 2, 3, 4): {add(1, 2, 3, 4)}\n')
    cd, dc = CreditCard(), DebitCard()
    cd.pay(100.5)
    dc.pay(100.5)
    print()
    car = Car()
    plane = Plane()
    start_vehicles(car)
    start_vehicles(plane)
    
