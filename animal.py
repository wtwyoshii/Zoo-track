class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species


lion = Animal("Leo", "Lion")
print("Name:", lion.name)
print("Species:", lion.species)