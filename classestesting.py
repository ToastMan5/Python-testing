class Animal:
    def __init__(self, alive=True, species="None", age=0, health=1, wisdom=0):
        self.wisdom = wisdom
        self.health = health
        self.age = age
        self.species = species
        self.alive = alive

    def __str__(self):
        return f"{self.species = }\n{self.alive = }\n{self.age = }\n{self.health = }\n{self.wisdom = }"

class Calc:
    wisom = 5
    def addition(self,a,b):
        return a + b
    def multiplication(self,a,b):
        return a * b

Joey = Animal(age=5)
print(Joey)

print(iter([1,2,3]))

calc = Calc()
print(calc.addition(5,4))
print(calc.multiplication(5,4))