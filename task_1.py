import logging
from abc import ABC, abstractmethod

logging.basicConfig(
    format=" %(message)s",
    level=logging.INFO,
    handlers=[logging.StreamHandler()],
)


class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass


class VehicleFactory(ABC):
    @abstractmethod
    def create_car(self, make: str, model: str) -> Car:
        pass

    @abstractmethod
    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        pass


class USVehicleFactory(VehicleFactory):
    def create_car(self, make: str, model: str) -> Car:
        return Car(make, f"{model} (US Spec)")

    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, f"{model} (US Spec)")


class EUVehicleFactory(VehicleFactory):
    def create_car(self, make: str, model: str) -> Car:
        return Car(make, f"{model} (EU Spec)")

    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, f"{model} (EU Spec)")


class Car(Vehicle):
    def __init__(self, make: str, model: str):
        self.make = make
        self.model = model

    def start_engine(self):
        logging.info(f"{self.make} {self.model}: Двигун запущено")


class Motorcycle(Vehicle):
    def __init__(self, make: str, model: str):
        self.make = make
        self.model = model

    def start_engine(self):
        logging.info(f"{self.make} {self.model}: Мотор заведено")


# Використання
us_factory = USVehicleFactory()
us_vehicle1 = us_factory.create_car("Toyota", "Corolla")
us_vehicle1.start_engine()

us_vehicle2 = us_factory.create_motorcycle("Harley-Davidson", "Sportster")
us_vehicle2.start_engine()


eu_factory = EUVehicleFactory()
eu_vehicle1 = eu_factory.create_car("Volkswagen", "Golf")
eu_vehicle1.start_engine()

eu_vehicle2 = eu_factory.create_motorcycle("Ducati", "Panigale")
eu_vehicle2.start_engine()
