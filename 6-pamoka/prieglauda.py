class Animal:
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.age = age

# sp

class Shelter:
    def __init__(self):
        self.animals = []

    def add(self, animal :Animal):
        self.animals.append(animal)

    def count(self):
        return len(self.animals)

    def count_species(self, species :Animal):
        return sum(1 for animal in self.animals if animal.species == species)

    def oldest(self):
        if self.animals: return max(self.animals, key=lambda animal: animal.age)
        else:            return None