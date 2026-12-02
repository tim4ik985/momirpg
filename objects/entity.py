from objects.base import Base
from objects.wall import Wall
from items.inventory import Inventory

class Entity(Base):
    def __init__(self, stage, x:int, y:int, max_hp:int, lvl:int, xp=0, xp_to_lvl_up=100,
                 inv_items=None, inv_capacity=10, name="UnknownEntity", char="?", color='ffffff',
                 collisions=None, tickrate=1, can_revive=False):
        super().__init__(x, y, char)
        self.stage = stage
        self.max_hp:int = max_hp
        self.hp:int = self.max_hp
        self.lvl:int = lvl
        self.name:str = name
        self.inv:Inventory = Inventory(items=inv_items, capacity=inv_capacity)
        self.color:str = color
        self.collisions:list = collisions if collisions is not None else (Wall,)
        self.tickrate:int = tickrate if tickrate > 0 else 1
        self.xp_to_lvl_up:int = xp_to_lvl_up if xp_to_lvl_up > 0 else 100
        if xp < xp_to_lvl_up:
            self.xp:int = xp 
        else:
            self.xp:int = xp % xp_to_lvl_up
            self.lvl += xp // xp_to_lvl_up
        self.can_revive:bool = can_revive

    def move(self, dx=0, dy=0):
        if not isinstance(self.stage.check_collision(self.x + dx, self.y), self.collisions):
            self.x += dx
        if not isinstance(self.stage.check_collision(self.x, self.y + dy), self.collisions):
            self.y += dy

    def take_damage(self, amount):
        if self.is_alive():
            self.hp -= amount
            if self.hp <= 0:
                self.hp = 0

    def heal(self, amount):
        if self.is_alive() or self.can_revive:
            self.hp += amount
            if self.hp > self.max_hp:
                self.hp = self.max_hp

    def gain_xp(self, amount):
        self.xp += amount
        while self.xp >= self.xp_to_lvl_up:
            self.xp -= self.xp_to_lvl_up
            self.lvl += 1

    def is_alive(self):
        return self.hp > 0

    def __str__(self):
        return (
            f"{self.name} ({self.x}, {self.y})\n"
            f"HP: {self.hp}/{self.max_hp}\n"
            f"Level: {self.lvl}\n"
            f"XP: {self.xp}/{self.xp_to_lvl_up}\n"
            f"Alive: {self.is_alive()}\n"
            f"Inventory: {self.inv.weight}/{self.inv.capacity}"
        )