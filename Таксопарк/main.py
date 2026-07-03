import random

class Car:
    def __init__(self, car_id, model, year, mileage = 0):
        self._car_id = car_id
        self._model = model
        self._year = year
        self._mileage = mileage
        self._status = "Доступна"
        self._driver = None
    @property
    def status(self):
        return self._status

class Driver:
    def __init__(self, tabel_number, full_name, experience, car = None):
        self._tabel_number = tabel_number
        self._full_name = full_name
        self._experience = experience
        self._car = car
        self._earning = 0
        self._driver_status = "Свободен"
    @property
    def driver_status(self):
        return self._driver_status

class Fleet:
     def __init__(self):
         self._cars = []
         self._drivers = []
     def add_car(self, car):
         self._cars.append(car)
     def add_driver(self, driver):
         self._drivers.append(driver)
     def appointment(self, car, driver):
         for element in self._cars:
             if element._car_id == car._car_id and element.status == "Доступна":
                 element._status = "На линии"
                 c = element
         for el in self._drivers:
             if el._tabel_number == driver._tabel_number and el._driver_status == "Свободен":
                 el._driver_status = "На линии"
                 d = el
         d._car = c
         c._driver = d

         print(f"Водитель {driver._full_name} с табельным номером {driver._tabel_number} был назначен на машину с id {car._car_id}")
     def start_repare(self, car):
         car._status = "В ремонте"
         print(f"Машина {car._car_id} отправлена в ремонт")
     def end_repare(self, car):
         car._status = "Доступна"
         print(f"Машина {car._car_id} возвращена с ремонта")
     def start_ride(self, car):
         car._mileage += random.randint(5, 50)
         print(f"Пробег {car._car_id} увеличился до {car._mileage}")


driver1 = Driver(1234, "Ставрогин Николай Всеволодович", 3)
car1 = Car(4321, "Тойота", 2025)
fleet = Fleet()
fleet.add_car(car1)
fleet.add_driver(driver1)
fleet.appointment(car1, driver1)
fleet.start_ride(car1)

