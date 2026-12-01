# The Factory Method Pattern takes the idea of object creation and hands it off to subclasses.
from abc import ABC, abstractmethod

class Food(ABC):
    @abstractmethod
    def make(self):
        raise NotImplementedError

class Burger(Food):
    def make(self):
        print("making burger")

class Fries(Food):
    def make(self):
        print("making fries")

class FoodFactory(ABC):
    @abstractmethod
    def get_food(self):
        raise NotImplementedError
    
    def make(self):
        food = self.get_food()
        food.make()

class BurgerFactory(FoodFactory):
    def __init__(self):
        super().__init__()

    def get_food(self):
        return Burger()

class FriesFactory(FoodFactory):
    def __init__(self):
        super().__init__()

    def get_food(self):
        return Fries()
    
# Client class
class Restaurant:
    def __init__(self):
        self.factories = {
            'burger': BurgerFactory,
            'fries': FriesFactory
        }
    
    def order_food(self, string):
        return self.factories[string]().make()        

if __name__ == '__main__':
    restaurant = Restaurant()
    # make a burger
    burger = restaurant.order_food('burger')
    # make fries
    fries = restaurant.order_food('fries')

