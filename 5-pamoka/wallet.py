class Wallet:
    def __init__(self, owner, money):
        self.owner = owner
        self.money = money

    def earn(self, amount :int):
        self.money += amount

    def spend(self, amount: int):
        if amount <= self.money:
            self.money -= amount
            return True
        else:
            return False

wallet = Wallet("Dino", 100)
wallet.earn(50)
result = wallet.spend(300)
if result:
    print("Nupirkta")
else:
    print("Per mažai pinigų")

print(f"Likutis: {wallet.money}")