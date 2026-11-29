class Property:
    def __init__(self, address, price, owner):
        self.address = address
        self.price = price
        self.owner = owner

properties = [
    Property("Ocean Drive 5", 420000, "Bankas"),
    Property("Palm Street 12", 185000, "Bankas"),
    Property("Keys Road 3", 310000, "Bankas"),
]



def is_expensive(prop):
    return prop.price > 250000


def cheapest(props):
    cheapest_found = 10 ** 100
    index = 0
    index_found = 0
    for prop in props:
        index += 1
        if prop.price < cheapest_found:
            cheapest_found = prop.price
            index_found = index -1

    return props[index_found]

def sell(prop, new_owner):
    prop.owner = new_owner


print(cheapest(properties))