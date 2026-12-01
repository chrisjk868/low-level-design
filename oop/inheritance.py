# Example basic inheritance in Python
class Animal:
    def __init__(self, name):
        self.name = name
        print("Animal instantiated")

    def make_sound(self):
        print('Animal made sound')

    def display_status(self):
        print(f'name: {self.name}')

    def dead(self):
        print('is dead')

    def alive(self):
        print('is alive')

class Dog(Animal):
    # Within a subclass it is common practice to initialize the parent class first
    def __init__(self, name):
        super().__init__(name)
        print("Dog instantiated")

    def make_sound(self):
        print(f'{self.name} is barking...')

# Multiple classes belonging to the Animal super class (Multiple inheritance)
class Cat(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed # Adding additional attributes to Cats class
        print("Cat instantiated")

    # Overriding method in Animal superclass
    def make_sound(self):
        print('Cat meowed...')

    # Overriding display status method in Animal superclass to display additional attributes
    def display_status(self):
        super().display_status()
        print(f'Cat breed: {self.breed}')
        print()

if __name__ == '__main__':
    dog = Dog('Zeus')
    print(dog.name)
    dog.make_sound()
    dog.alive()
    dog.dead()
    print()
    cat = Cat('Arthur', 'Sphinx')
    print(cat.name)
    cat.make_sound()
    cat.display_status()