from abc import ABC, abstractmethod


class Ship(ABC):
    @abstractmethod
    def sail(self):
        pass


class CargoShip(Ship):
    def __init__(self, cargo_weight):
        self.cargo_weight = cargo_weight

    def sail(self):
        print(f"Вантажний корабель перевозить вантаж: {self.cargo_weight}т")


class Tanker(CargoShip):
    def __init__(self, cargo_weight, liquid_type):
        super().__init__(cargo_weight)
        self.liquid_type = liquid_type

    def sail(self):
        print(f"Танкер перевозить {self.liquid_type}: {self.cargo_weight}т")



ship1 = CargoShip(50000)
ship1.sail()

ship2 = Tanker(120000, "нафту")
ship2.sail()
