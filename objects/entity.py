from objects.base import Base
from objects.wall import Wall

class Entity(Base):
    def __init__(self, stage, x, y, max_hp, lvl, inv=None, name="UnknownEntity", char="?", color='ffffff', collisions=Wall, tickrate=1):
        super().__init__(x, y, char)
        self.stage = stage
        self.max_hp = max_hp
        self.hp = self.max_hp
        self.lvl = lvl
        self.name = name
        self.inv = inv if inv is not None else []
        self.color = color
        self.collisions = collisions
        self.tickrate = tickrate

    def move(self, dx=0, dy=0):
        if not isinstance(self.stage.check_collision(self.x + dx, self.y), self.collisions):
            self.x += dx
        if not isinstance(self.stage.check_collision(self.x, self.y + dy), self.collisions):
            self.y += dy

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp <= 0:
            self.hp = 0

    def heal(self, amount):
        self.hp += amount
        if self.hp > self.max_hp:
            self.hp = self.max_hp

    def is_alive(self):
        return self.hp > 0

    def __str__(self):
        return f'{self.name} at x{self.x} y{self.y}: (hp:{self.hp}/{self.max_hp}, lvl:{self.lvl}. inv:{self.inv})'