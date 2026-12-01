# Observer Pattern
# - Defines a one to many dependency between objects
# - When a subject (object) state is changed, all other observers of that subject are automatically notified and updated

class SuperMarket:
    def __init__(self, revenue_tracker, customer_tracker, item_tracker):
        self.__revenue = 0
        self.__customers = 0
        self.__sold = 0
        self.revenue_tracker = revenue_tracker
        self.customer_tracker = customer_tracker
        self.item_tracker = item_tracker
    
    def new_data(self, revenue, customers, sold):
        self.__revenue = revenue
        self.__customers = customers
        self.__sold = sold
        (self.revenue_tracker).add_revenue(self.__revenue)
        (self.customer_tracker).add_customers(self.__customers)
        (self.item_tracker).sell_items(self.__sold)


class RevenueTracker:
    def __init__(self):
        self.__revenue = 0

    def add_revenue(self, revenue):
        self.__revenue += revenue

    def show_revenue(self):
        print(f"Current Revenue: {self.__revenue}")

class CustomerTacker:
    def __init__(self):
        self.__customers = 0
    
    def add_customers(self, customers):
        self.__customers += customers
    
    def show_customers(self):
        print(f"Current customers: {self.__customers}")

class ItemTracker:
    def __init__(self):
        self.__items = 0

    def sell_items(self, items):
        self.__items += items
    
    def show_sold_items(self):
        print(f"Total sold items: {self.__items}")


# Supermarket Client that pushes data to SuperMarket
if __name__ == '__main__':
    revenue_tracker = RevenueTracker()
    customer_tracker = CustomerTacker()
    item_tracker = ItemTracker()
    supermarket = SuperMarket(revenue_tracker, customer_tracker, item_tracker)
    supermarket.new_data(20, 1, 1)
    revenue_tracker.show_revenue()
    customer_tracker.show_customers()
    item_tracker.show_sold_items()
    print()
    supermarket.new_data(30, 4, 5)
    revenue_tracker.show_revenue()
    customer_tracker.show_customers()
    item_tracker.show_sold_items()

# As you can see with this naive approach it violates quite a few SOLID principles:
# - Dependency Inversion: SuperMarket is tightly coupled with all trackers
# - Open Closed: If we need to add more observers and modules (Trackers) then we would have to modify SuperMarket class
