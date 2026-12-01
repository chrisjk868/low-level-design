# Example of a Singleton that isn't thread safe
# In python __new__ dunder method is always called before __init__
# __new__ is used for object creation and instantiation where memory is actually allocated
# __init__ is used for setting up the object or class instance itself with specific attributes
class LazySingleton:

    # Class Attribute
    _instance = None

    # cls: allows you to modify class level data
    # cls -> LazySingleton ~ The class itself
    # self -> LazySingleton() ~ The object itself
    def __new__(cls):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance

# Example of thread safe singleton
from threading import Lock
class ThreadSafeSingleton:
    _instance = None
    _lock = Lock()

    def __new__(cls):
        # Acquire the lock for current thread
        with cls._lock:
            # Set the instance if it doesn't exist
            if not cls._instance:
                cls._instance = super().__new__(cls)
        return cls._instance

# Most robust singleton
# Enum allows us to make the specified instance member immutable
from enum import Enum
class Singleton(Enum):

    # In python each Enum member is one instance of the Singleton class
    # Each enum member is only ever instantiated once
    INSTANCE = 'singleton'

    def __init__(self, _):
        self.counter = 0
    
    def incr(self):
        self.counter += 1
    
    def get_counter(self):
        return self.counter
    
    # Implement get instance here to get a single instance of Singleton
    @classmethod
    def get_instance(cls):
        return cls.INSTANCE


if __name__ == '__main__':
    s1 = Singleton.get_instance()
    s2 = Singleton.get_instance()
    print(s1 is s2)
    s1.incr()
    print(s1.get_counter())
    s2.incr()
    print(s2.get_counter())
