from archer import Archer
from fort import Fort
from mobile_house import MobileHouse


archer1 = Archer(1, "Лучник 1", 0, 0, 100)
archer2 = Archer(2, "Лучник 2", 5, 5, 100)
fort = Fort(3, "Крепость", 10, 10, True)
house = MobileHouse(4, "Мобильный дом", 2, 2, True)

print("Объекты игры:")
print(archer1.getId(), archer1.getName())
print(archer2.getId(), archer2.getName())
print(fort.getId(), fort.getName())
print(house.getId(), house.getName())

print("\nПеремещение лучника:")
archer1.move(3, 4)
print("Координаты:", archer1.getX(), archer1.getY())

print("\nАтака лучника:")
print("Здоровье до атаки:", archer2.getHp())
archer1.attack(archer2)
print("Здоровье после атаки:", archer2.getHp())

print("\nАтака крепости:")
print("Крепость построена:", fort.isBuilt())
fort.attack(archer2)
print("Здоровье лучника:", archer2.getHp())

print("\nПеремещение дома:")
house.move(7, 8)
print("Координаты:", house.getX(), house.getY())

print("\nПроверка состояния юнита:")
print("Лучник жив:", archer2.isAlive())
archer2.receiveDamage(50)
print("Здоровье:", archer2.getHp())
print("Лучник жив:", archer2.isAlive())