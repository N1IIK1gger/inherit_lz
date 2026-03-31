#Вариант 2


class Vehicle: 
    def __init__(self,  #конструктор с атрибутами
                brand, 
                model,
                year):
        self.brand = brand
        self.model = model
        self.year = year


    def info(self): #метод для вывода всей инфы
        print('Бренд:', self.brand)
        print('Модель:', self.model)
        print('Год выпуска:', self.year)


class Car(Vehicle): 
    def __init__(self,  #доп.атрибуты
                brand, 
                model, 
                year,
                fuel_type, 
                max_speed,
                engine_capacity,
                rotation_speed):
        super().__init__(brand, model, year) #вызываем конструктор род.класса
        self.fuel_type = fuel_type
        self.max_speed = max_speed
        self.engine_capacity = engine_capacity
        self.rotation_speed = rotation_speed


    def info(self):
        super().info()
        print('Тип топлива:', self.fuel_type)
        print('Максимальная скорость:', self.max_speed)
        print('Объём двигателя (см³):', self.engine_capacity)
        print('Угловая скорость (об/ мин):', self.rotation_speed)


    def engine_power_calc(self): #метод для расчета мощности двигателя
        engine_power = (self.engine_capacity * self.rotation_speed)/9550 
        return engine_power