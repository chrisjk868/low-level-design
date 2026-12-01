# The naive approach violates the open closed principle if we need to add new strategies

class Order:
    def __init__(self, weight, distance):
        self.weight = weight
        self.distance = distance

class ShippingService:

    flat = 10

    def __init__(self, order):
        self.order = order

    def calculate_cost(self, strategy):
        if strategy == 'flat':
            return ShippingService.flat
        elif strategy == 'weight':
            return 3 * self.order.weight
        elif strategy == 'distance':
            return 0.5 * self.order.distance
        
if __name__ == '__main__':
    order = Order(20, 1000)
    shipping_service = ShippingService(order)
    print(f'Flat: {shipping_service.calculate_cost(strategy="flat")}')
    print(f'Weight: {shipping_service.calculate_cost(strategy="weight")}')
    print(f'Distance: {shipping_service.calculate_cost(strategy="distance")}')
