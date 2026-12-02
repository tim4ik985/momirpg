from objects.wall import Wall
from objects.entity import Entity
from objects.player import Player
from objects.enemy import Enemy
from random import randrange

class Stage:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.entities = []
        self.walls = self.__generate_walls()

    def __generate_walls(self):
        walls = []
        for x in range(self.width):
            walls.append(Wall(x, 0))
            walls.append(Wall(x, self.height - 1))
        for y in range(self.height):
            walls.append(Wall(0, y))
            walls.append(Wall(self.width - 1, y))
        return walls

    def add_entity(self, entity):
        if isinstance(entity, Entity) and entity not in self.entities:
            self.entities.append(entity)

    def add_wall(self, x, y, color='eeeeee'):
        self.walls.append(Wall(x, y, color))

    def remove_entity(self, entity):
        if entity in self.entities:
            self.entities.remove(entity)

    def remove_wall(self, wall):
        if wall in self.walls:
            self.walls.remove(wall)

    def check_collision(self, x, y):
        for wall in self.walls:
            if wall.x == x and wall.y == y:
                return wall
        for entity in self.entities:
            if entity.x == x and entity.y == y:
                return entity
        return False

    def get_object_at(self, x, y):
        for wall in self.walls:
            if wall.x == x and wall.y == y:
                return wall
        for entity in self.entities:
            if entity.x == x and entity.y == y:
                return entity
        return None

    def get_players(self):
        return [entity for entity in self.entities if isinstance(entity, Player)]

    def spawn(self, type, x=None, y=None):
        if self.width * self.height == len(self.entities) + len(self.walls) - 4:
            return None
        if self.get_object_at(x, y) is not None:
            return None
        elif x is None or y is None:
            while True:
                spawn_x = x if x is not None else randrange(1, self.width - 1)
                spawn_y = y if y is not None else randrange(1, self.height - 1)
                if self.get_object_at(spawn_x, spawn_y) is None:
                    x, y = spawn_x, spawn_y
                    break
        if type.lower() == 'goblin':
            self.add_entity(Enemy(self, x, y, 50, 5, name='Goblin', char='G', color='11ff11', enemy_type='Aggressive', vision_range=20))
            return self.entities[-1]
        elif type.lower() == 'skeleton':
            self.add_entity(Enemy(self, x, y, 30, 10, name='Skeleton', char='S', color='999999', enemy_type='Passive', vision_range=25))
            return self.entities[-1]

    def tick(self, tick_num):
        for entity in self.entities:
            if isinstance(entity, Enemy):
                entity.tick(tick_num, self)
            else:
                entity.tick(tick_num)