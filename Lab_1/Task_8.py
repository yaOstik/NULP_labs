raw_cars = "aUdi; bmW; pOrScHe ; toYoTa;  MeRcEdEs "
cars_list = raw_cars.split(";")
for i in range(len(cars_list)):
    car = cars_list[i].strip()
    if car.lower() == "bmw":
        cars_list[i] = car.upper()
    else:
        cars_list[i] = car.capitalize()
print(cars_list)