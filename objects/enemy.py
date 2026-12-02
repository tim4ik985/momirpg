from objects.entity import Entity
from objects.wall import Wall
from random import choice
from engine.enemy_behavior import EnemyBehavior

class Enemy(Entity):
    def __init__(self, stage, x, y, max_hp=50, lvl=1, inv_items=None, inv_capacity=10,
                 name="Enemy", char="E", color="#ff5555", 
                 collisions=None, tickrate=2, enemy_type="DefaultEnemy", vision_range=25):
        super().__init__(stage=stage, x=x, y=y,max_hp=max_hp, lvl=lvl, 
                         inv_items=inv_items, inv_capacity=inv_capacity, name=name, char=char, color=color, 
                         collisions=collisions if collisions is not None else (Enemy, Wall), 
                         tickrate=tickrate)
        self.enemy_type = enemy_type
        self.vision_range = vision_range
        self.enemy_behavior = EnemyBehavior(self, self.enemy_type)

    def tick(self, tick_num, stage):
        self.enemy_behavior.tick(tick_num, stage)