class Animal:
    def __init__(self, alive=True, species="None", age=0, health=1, wisdom=0):
        self.wisdom = wisdom
        self.health = health
        self.age = age
        self.species = species
        self.alive = alive

    def __str__(self):
        return f"{self.species = }\n{self.alive = }\n{self.age = }\n{self.health = }\n{self.wisdom = }"
Joey = Animal(False, "Hi")
print(Joey)


