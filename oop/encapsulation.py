# Example of encapsulation in Python
# public: is accessible anywhere
# _protected: is accessible within class and subclasses
# __private: is only accessible within class
# This format can be used on either functions or methods

class BankAccount:
    def __init__(self):
        self.__account_holder = ""
        self.__amount = 0

    def __check_amount(self, amount):
        return amount > 0

    # Getters
    def get_account_holder(self):
        return self.__account_holder
    
    def get_amount(self):
        return self.__amount

    # Setters
    def set_account_holder(self, name):
        self.__account_holder = name
    
    def deposit(self, amount):
        if self.__check_amount(amount):
            self.__amount += amount
        else:
            print("Invalid deposit amount")

if __name__ == '__main__':
    bank_account = BankAccount()
    bank_account.set_account_holder('Chris')
    print(f'Current account holder: {bank_account.get_account_holder()}')
    bank_account.deposit(50)
    print(f'Current account amount: {bank_account.get_amount()}')
    bank_account.deposit(-50)
    print(f'Current account amount: {bank_account.get_amount()}')
    bank_account.deposit(0)
    print(f'Current account amount: {bank_account.get_amount()}')
