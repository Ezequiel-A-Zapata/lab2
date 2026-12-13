from building import Building
from attacker import Attacker


class Fort(Building, Attacker):
    def __init__(self, id, name, x, y, built):
        super().__init__(id, name, x, y, built)
        self._damage = 30

    def attack(self, unit):
        if self.isBuilt():
            unit.receiveDamage(self._damage)