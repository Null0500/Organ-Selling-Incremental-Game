import animals
import random

class BlindBox:
    def __init__(self, name, cost):
        self.name = name
        self.cost = cost
    
    def purchaseBox(self, moneyVariable):
        if moneyVariable >= self.cost:
            moneyVariable -= self.cost

        self.openBox(self.name)

    def openBox(self):
        try: f = open("inventory.csv", "x")
        except: f = open("inventory.csv", "a")

        animal = ""


        f.write(f"{animal}")