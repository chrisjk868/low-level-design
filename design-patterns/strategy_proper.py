# Use when you need different strategies or algorithms to achieve something

from abc import ABC, abstractmethod

class Order:
    def __init__(self, weight, distance):
        self.weight = weight
        self.distance = distance

class ShippingService:
    def __init__(self, order, strategy):
        self.order = order
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def calculate_cost(self):
        return (self.strategy).calculate_cost(self.order)
    
class Cost(ABC):
    @abstractmethod
    def calculate_cost(self, order: Order):
        raise NotImplementedError

class FlatCost(Cost):
    def calculate_cost(self, _):
        return 10

class WeightCost(Cost):
    def calculate_cost(self, order):
        return 3 * order.weight

class DistanceCost(Cost):
    def calculate_cost(self, order):
        return 0.5 * order.distance

if __name__ == '__main__':
    order = Order(20, 1000)
    flat_cost = FlatCost()
    weight_cost = WeightCost()
    distance_cost = DistanceCost()

    shipping_service = ShippingService(order, flat_cost)
    print(f'Flat: {shipping_service.calculate_cost()}')

    shipping_service.set_strategy(weight_cost)
    print(f'Weight: {shipping_service.calculate_cost()}')
    
    shipping_service.set_strategy(distance_cost)
    print(f'Distance: {shipping_service.calculate_cost()}')
