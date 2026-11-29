class Pizza:
    def __init__(self, name, price):
        self.name = name
        self.price = price

#sp

class Order:
    def __init__(self, customer :str):
        if customer.strip() != '':
            self.customer = customer
            self.pizzas = []
            self.__paid = False
        else:
            raise ValueError

    def add_pizza(self, pizza :Pizza):
        if not self.__paid:
            self.pizzas.append(pizza)
            return True
        else:
            return False

    def total(self):
        total = sum([pizza.price for pizza in self.pizzas])
        return total

    def __str__(self):
        return f"Užsakymas ({self.customer}): {len(self.pizzas)} vnt., {self.total():.2f} €"

    def pay(self):
        self.__paid = True

    def is_paid(self):
        return self.__paid

