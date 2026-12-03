from objects.wall import Wall
from objects.entity import Entity
from objects.player import Player
from objects.enemy import Enemy
from random import randrange, choice

class Stage:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.entities = []
        self.walls = []
        self.tick_count = 0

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

    def spawn(self, type, x=None, y=None, count=1, can_stack=False, entity=None):
        output = []
        if count <= 0:
            return output
        if x is not None and y is not None and not can_stack:
            count = 1
        blocked_types = (Wall,) if can_stack else (Wall, Entity)
        def create_entity(spawn_x, spawn_y):
            if type.lower() == 'goblin':
                return Enemy(
                    self, spawn_x, spawn_y, 50, 5,
                    name='Goblin', char='G',
                    color='11ff11',
                    enemy_type='Agressive',
                    vision_range=7
                )
            elif type.lower() == 'skeleton':
                return Enemy(
                    self, spawn_x, spawn_y, 30, 10,
                    name='Skeleton', char='S',
                    color='999999',
                    enemy_type='Passive',
                    vision_range=5
                )
            return None
        for _ in range(count):
            positions = []
            min_x = x if x is not None else 1
            max_x = x if x is not None else self.width - 2
            min_y = y if y is not None else 1
            max_y = y if y is not None else self.height - 2
            for spawn_x in range(min_x, max_x + 1):
                for spawn_y in range(min_y, max_y + 1):
                    obj_at_pos = self.get_object_at(spawn_x, spawn_y)
                    if not isinstance(obj_at_pos, blocked_types):
                        positions.append((spawn_x, spawn_y))
            if not positions:
                break
            spawn_x, spawn_y = choice(positions)
            if entity is not None:
                obj = entity
                obj.x = spawn_x
                obj.y = spawn_y
                entity = None
            else:
                obj = create_entity(spawn_x, spawn_y)
            if obj is None:
                break
            self.add_entity(obj)
            output.append(obj)
        return output

    def tick(self):
        for entity in self.entities:
            if isinstance(entity, Enemy):
                entity.tick(self.tick_count, self)
            else:
                entity.tick(self.tick_count)
        self.tick_count += 1