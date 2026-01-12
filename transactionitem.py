
# Name: Bryce Sherman

# File Purpose: Defines the Transaction Item class

class TransactionItem:
    def __init__(self):
        self.__id = 0
        self.__name = ''
        self.__quantity = 0
        self.__price = 0

    def get_id(self):
        return self.__id

    def get_name(self):
        return self.__name

    def get_quantity(self):
        return self.__quantity

    def get_price(self):
        return self.__price

    def set_id(self, new_id):
        self.__id = new_id

    def set_name(self, new_name):
        self.__name = new_name

    def set_quantity(self, new_quantity):
        self.__quantity = new_quantity

    def set_price(self, new_price):
        self.__price = new_price

    def calc_cost(self):
        return self.__quantity * self.__price

    def __str__(self):
        return f'{self.__id}  {self.__name}  Quantity: {self.__quantity}  Price: ${self.__price:.2f}  Total: ${self.calc_cost():.2f}'
