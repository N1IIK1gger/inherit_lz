from vehicle import Car

def main():
    print('Введите данные автомобиля ')
    brand = input('Бренд автомобиля: ') #ввод данных для программы
    model = input('Модель автомобиля: ')
    year = int(input("Год выпуска: "))
    fuel_type = input('Тип топлива: ')
    max_speed = int(input('Максимальная скорость в км/ч : '))
    engine_capacity = float(input('Объём двигателя в см³: '))
    rotation_speed = float(input('Скорость вращения в об/мин: '))
    car = Car(brand, model, year, fuel_type, max_speed, engine_capacity, rotation_speed) #присваивание переменной
    car.info() #вызов функции класса
    P= car.engine_power_calc() 
    print('Мощность двигателя в кВт:',P)
if __name__ == '__main__':
    main()