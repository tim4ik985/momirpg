from objects.entity import Entity
from objects.wall import Wall
from random import choice

class Enemy(Entity):
    def __init__(self, stage, x, y, max_hp=50, lvl=1, inv=None, name="Enemy", char="E", color="#ff5555", collisions=None, tickrate=2):
        super().__init__(stage, x, y, max_hp, lvl, inv, name, char, color, collisions if collisions is not None else(Enemy, Wall), tickrate)

    def tick(self, tick_num):
        if tick_num % self.tickrate == 0:
            dx = choice([-1, 0, 1])
            dy = choice([-1, 0, 1])
            self.move(dx, dy)