from abc import ABC, abstractmethod

class Transport(ABC):

    def __init__(self,seats, ticket_price):
        self.seats = seats
        self.ticket_price = ticket_price

    @abstractmethod
    def get_transport_type(self):
        pass

    def calculate_trip_revenue(self):
        return self.seats * self.ticket_price

    def get_info(self):
        return (
        f"{self.get_transport_type()} "
        f"Місць: {self.seats}  "
        f"Квиток: {self.ticket_price:.2f} грн  "
        f"Виручка за 1 рейс: {self.calculate_trip_revenue():.2f} грн"
        )



class Car(Transport):

    def __init__(self, seats, ticket_price):
        super().__init__(seats, ticket_price)

    def get_transport_type(self):
        return "Автомобіль"



class Bus(Transport):

    def __init__(self,seats, ticket_price):
        super().__init__(seats, ticket_price)

    def get_transport_type(self):
        return "Автобус"
    
    
class Minibus(Transport):

    def __init__(self, seats, ticket_price):
        super().__init__(seats, ticket_price)

    def get_transport_type(self):
        return "Маршрутка"


car = Car(4, 350)
bus = Bus(45, 750)
minibus = Minibus(20,120)
for item in (car, bus, minibus):
    print(item.get_info())