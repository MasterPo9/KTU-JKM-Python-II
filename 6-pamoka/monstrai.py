class Monster:
    def __init__(self, name, level):
        self.name = name
        if level not in range (1, 101):
            raise ValueError
        self.__level = level

    def get_level(self):
        return self.__level

    def level_up(self):
        if self.__level < 100:
            self.__level += 1
            return True
        else:
            return False

