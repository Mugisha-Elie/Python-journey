cars = ["audi", "toyota", "bmw", "mercedes"]

for car in cars:
    if car == "bmw":
        print(car.upper())
    else:
        print(car.title())


age_0 = 18
age_1 = 21

if (age_0 >= 18) or (age_1 < 18):
    print("Bye")
else:
    print("Hi")

print('bmw' in cars)
print('camaro' not in cars)