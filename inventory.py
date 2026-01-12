
# Name: Bryce Sherman

# File Purpose: Defines the Inventory class

class Inventory:
    def __init__(self, item_id, name, stock, price):
        self.__id = item_id
        self.__name = name
        self.__stock = stock
        self.__price = price

    def get_id(self):
        return self.__id

    def get_name(self):
        return self.__name

    def get_stock(self):
        return self.__stock

    def get_price(self):
        return self.__price

    def restock(self, stock):
        if stock > 0:
            self.__stock += stock
            return True
        else:
            return False

    def purchase(self, pur_quantity):
        if pur_quantity <= self.__stock:
            self.__stock -= pur_quantity
            return True
        else:
            return False

    def __str__(self):
        return f'{self.__id} {self.__name} ${self.__price:.2f} (Stock: {self.__stock})'
