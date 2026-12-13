from unit import Unit
from attacker import Attacker
from moveable import Moveable


class Archer(Unit, Attacker, Moveable):
    def __init__(self, id, name, x, y, hp):
        super().__init__(id, name, x, y, hp)
        self._damage = 20

    def attack(self, unit):
        if self.isAlive():
            unit.receiveDamage(self._damage)

    def move(self, x, y):
        if self.isAlive():
            self._x = x
            self._y = y