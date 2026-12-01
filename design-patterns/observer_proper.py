# Correct observer pattern
from abc import ABC, abstractmethod

# Observer Interface 
class Tracker(ABC):
    @abstractmethod
    def update(self, supermarket):
        raise NotImplementedError
    
    @abstractmethod
    def get_data(self):
        raise NotImplementedError

# Concrete observers
class RevenueTracker(Tracker):
    def __init__(self):
        self.__revenue = 0

    def update(self, supermarket):
        self.__revenue += supermarket.get_revenue()

    def get_data(self):
        print(f"Current Revenue: {self.__revenue}")

class CustomerTacker(Tracker):
    def __init__(self):
        self.__customers = 0
    
    def update(self, supermarket):
        self.__customers += supermarket.get_customers()
    
    def get_data(self):
        print(f"Current customers: {self.__customers}")

class ItemTracker(Tracker):
    def __init__(self):
        self.__items = 0

    def update(self, supermarket):
        self.__items += supermarket.get_items()
    
    def get_data(self):
        print(f"Total sold items: {self.__items}")

# Subject Interface
class Market(ABC):
    @abstractmethod
    def registerObserver(self, tracker):
        raise NotImplementedError
    
    @abstractmethod
    def removeObserver(self, tracker):
        raise NotImplementedError
    
    @abstractmethod
    def notifyObservers(self):
        raise NotImplementedError

# Concrete Subjects
class SuperMarket(Market):
    def __init__(self):
        self.__revenue = 0
        self.__customers = 0
        self.__sold = 0
        self.__observers = list()

    def registerObserver(self, tracker):
        self.__observers.append(tracker)
        print(self.__observers)
    
    def removeObserver(self, tracker):
        self.__observers.remove(tracker)
    
    def notifyObservers(self):
        for tracker in self.__observers:
            tracker.update(self)

    def update_data(self, revenue, customers, sold):
        self.__set_revenue(revenue)
        self.__set_customers(customers)
        self.__set_items(sold)
        self.notifyObservers()

    # Setter and Getters
    def get_revenue(self): return self.__revenue
    def __set_revenue(self, revenue): self.__revenue = revenue
    def get_customers(self): return self.__customers
    def __set_customers(self, customers): self.__customers = customers
    def get_items(self): return self.__sold
    def __set_items(self, sold): self.__sold = sold

# SuperMarket Client
if __name__ == '__main__':
    # Create Subject
    supermarket = SuperMarket()

    # Create observers that are needed
    revenue_tracker = RevenueTracker()
    customer_tracker = CustomerTacker()
    item_tracker = ItemTracker()

    # Register observers
    supermarket.registerObserver(revenue_tracker)
    supermarket.registerObserver(customer_tracker)
    supermarket.registerObserver(item_tracker)

    # Simulate updates
    supermarket.update_data(10, 2, 5)
    revenue_tracker.get_data()
    customer_tracker.get_data()
    item_tracker.get_data()
    print()

    supermarket.update_data(10, 2, 5)
    revenue_tracker.get_data()
    customer_tracker.get_data()
    item_tracker.get_data()
    print()

    supermarket.update_data(10, 2, 5)
    revenue_tracker.get_data()
    customer_tracker.get_data()
    item_tracker.get_data()
    print()

    supermarket.removeObserver(customer_tracker)

    supermarket.update_data(10, 2, 5)
    revenue_tracker.get_data()
    customer_tracker.get_data()
    item_tracker.get_data()
    