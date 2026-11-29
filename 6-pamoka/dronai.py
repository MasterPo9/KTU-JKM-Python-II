class Drone:
    def __init__(self, name):
        self.name = name
        self.battery = 100

    def __str__(self):
        return f"Dronas {self.name}: {self.battery} %"

    def fly(self, minutes):
        self.battery -= minutes * 2

    def charge(self):
        self.battery = 100