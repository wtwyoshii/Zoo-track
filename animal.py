class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    def make_sound(self):
        print("Animal makes a sound")

class Lion(Animal):
    def __init__(self, name):
        super().__init__(name, "Lion")

    def make_sound(self):
        print("Roar! The lion roars loudly")

leo = Lion("Leo")
leo.make_sound()