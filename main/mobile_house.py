from building import Building
from moveable import Moveable


class MobileHouse(Building, Moveable):
    def __init__(self, id, name, x, y, built):
        super().__init__(id, name, x, y, built)

    def move(self, x, y):
        self._x = x
        self._y = y