from enum import Enum
from abc import ABC, abstractmethod
from typing import Set

class PaymentType(Enum):
    CARD = 0
    CASH = 1
    APPLE_PAY = 2

class IngredientType(Enum):
    RICE = 0
    NOODLES = 0
    CHICKEN = 0
    BEEF = 0
    WATER = 0
    COKE = 0
    BEER = 0

class Reservation:
    def __init__(self, date, size):
        self.date = date
        self.size = size

class Payment:
    def __init__(self, payment_type: PaymentType, amount: int, tips: int):
        self.payment_type = payment_type
        self.amount = amount
        self.tips = tips

class Order:
    def __init__(self, table, item):
        self.item = item
        self.table = table
        self.done = False

    def get_total_cost(self):
        cost = 0
        for item in self.items:
            cost += item.cost
        return cost

class MenuItem(ABC):
    def __init__(self, name, cost, ingredients):
        self.name = name
        self.cost = cost
        self.ingredients: Set[IngredientType] = ingredients # Ingredients needed to make current menu item

    # Return true if menu item can be made
    # False if not
    def available(self, inventory):
        for ingredient in self.ingredients:
            if not inventory.available(ingredient):
                return False
        return True
    
class Menu:
    def __init__(self):
        self.menu = {} # item name -> MenueItem

    def add_menu_item(self, item):
        self.menu[item.name] = item

    def remove_menu_item(self, item):
        if item.name in self.menu:
            del self.menu[item.name]

class Burger(MenuItem):
    def __init__(self, name, cost, ingredients):
        super().__init__(name, cost, ingredients)

class FriedRice(MenuItem):
    def __init__(self, name, cost, ingredients):
        super().__init__(name, cost, ingredients)

class FriedNoodle(MenuItem):
    def __init__(self, name, cost, ingredients):
        super().__init__(name, cost, ingredients)

class Table:
    def __init__(self, size):
        self.customer = None
        self.order = None
        self.date = None
        self.size = size

class Staff(ABC):
    def __init__(self, first_name, last_name):
        self.id = id
        self._shift = None
        self._salary = 0
        self.first_name = first_name
        self.last_name = last_name
        self.occupied = False
    
    def view_inventory(self, restaurant):
        return restaurant.inventory

class Waiter(Staff):
    def __init__(self, first_name, last_name):
        super().__init__(first_name, last_name)
        self.assigned_table = None
        self.rating = 0
        self._tips = 0
    
    def get_tips(self):
        return self._tips
    
    def add_tips(self, tips):
        self._tips += tips

class Manager:
    def __init__(self, first_name, last_name):
        super().__init__(first_name, last_name)
    
    def get_shift(self, employee):
        return employee._shift
    
    def set_shift(self, employee, shift):
        employee._shift = shift
    
    def get_salary(self, employee):
        return employee._salary

    def set_salary(self, employee, salary):
        employee._salary = salary

class Cook:
    def __init__(self, first_name, last_name):
        super().__init__(first_name, last_name)
        self.orders = 0

    def make(self):
        self.order += 1

class Customer:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

# Singleton
class Restaurant(Enum):

    RESTAURANT = 'restaurant_instance'

    def __init__(self, inventory, menu):
        self.revenue = 0
        self.inventory = inventory
        self.menu = menu
        self.tables = []
        self.staff = {}

    def book(self, customer, reservation):
        # Reserve a table of correct size if there are vacancies
        for table in self.tables:
            if not table.customer and table.size == reservation.size:
                table.customer = customer
                table.date = reservation.date
                return True
        return False
    
    def pay(self, customer, payment_type, tips):
        table =  self.__find_customer(customer)
        if not table:
            return False
        food_cost = table.order.get_total_cost()
        self.revenue = food_cost + tips
        return Payment(payment_type=payment_type, amount=food_cost, tips=tips)
        
    def view_menu(self):
        makeable = []
        # See available menu items in the restaurant
        for item_name, menu_item in self.menu.menu.items():
            if menu_item.available(self.inventory):
                makeable.append(item_name)
        return makeable
    
    def place_order(self, customer, table, order):
        makeable = set(self.view_menu())
        for table in self.tables:
            if table.customer == customer and order.item.name in makeable:
                table.order = order
                # Use ingredients from inventory
                for ingredient in order.item.ingredients:
                    self.inventory.use(ingredient)
                return True
        return False
    
    def __find_customer(self, customer):
        for table in self.tables:
            if table.customer == customer:
                return table
        return None

    def add_table(self, table):
        self.table.append(table)

    def add_staff(self, staff):
        self.staff[staff.id] = staff

    def remove_staff(self, staff):
        if staff.id in self.staff:
            del self.staff[staff.id]

    @classmethod
    def get_instance(cls):
        return cls.RESTAURANT

# Singleton
class Inventory(Enum):

    INVENTORY = 'inventory_instance'

    def __init__(self, _):
        self.ingredients = {ingredient: 0 for ingredient in IngredientType}

    def add(self, ingredient):
        self.ingredients[ingredient] += 1

    def use(self, ingredient):
        if self.ingredients[ingredient] > 0:
            self.ingredients[ingredient] -= 1

    def available(self, ingredient):
        return self.ingredients[ingredient] > 0
    
    @classmethod
    def get_instance(cls):
        return cls.INVENTORY
