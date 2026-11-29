from objects.base import Base

class Entity(Base):
    def __init__(self, stage, x, y, max_hp, lvl, inv=None, name="UnknownEntity", char="?"):
        super().__init__(x, y, char)
        self.stage = stage
        self.max_hp = max_hp
        self.hp = self.max_hp
        self.lvl = lvl
        self.name = name
        self.inv = inv if inv is not None else []

    def move(self, dx=0, dy=0):
        self.x += dx
        self.y += dy
        if self.stage.check_collision(self.x, self.y):
            self.x -= dx
            self.y -= dy

    def check_collision(self, x, y):
        return self.stage.check_collision(x, y)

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