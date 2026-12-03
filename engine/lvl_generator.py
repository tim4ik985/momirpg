from engine.stage import Stage
from objects.wall import Wall
from random import randrange, choice

class Generator:
    def __init__(self, stage):
        self.stage = stage

    def perimeter(self):
        walls = []
        for x in range(self.stage.width):
            walls.append(Wall(x, 0))
            walls.append(Wall(x, self.stage.height - 1))
        for y in range(self.stage.height):
            walls.append(Wall(0, y))
            walls.append(Wall(self.stage.width - 1, y))
        self.stage.walls = walls

    def __wall_at(self, x, y):
        if 0 <= x < self.stage.width and 0 <= y < self.stage.height:
            if not self.stage.check_collision(x, y):
                self.stage.add_wall(x, y)

    def wall_line(self, x, y, length, axis='x'):
        if axis == 'x':
            for x in range(x, x + length):
                self.__wall_at(x, y)
        else:
            for y in range(y, y + length):
                self.__wall_at(x, y)

    def random_walk(self, start_x, start_y, steps):
        x, y = start_x, start_y
        last_dx, last_dy = 0, 0
        dx, dy = 0, 0
        for _ in range(steps):
            self.__wall_at(x, y)
            direction = choice([['up', 'down', 'left', 'right'], 'continue'])
            if isinstance(direction, list):
                direction = choice(direction)
            if direction == 'up' and y > 0:
                y -= 1
                dx, dy = 0, -1
            elif direction == 'down' and y < self.stage.height - 1:
                y += 1
                dx, dy = 0, 1
            elif direction == 'left' and x > 0:
                x -= 1
                dx, dy = -1, 0
            elif direction == 'right' and x < self.stage.width - 1:
                x += 1
                dx, dy = 1, 0
            elif direction == 'continue':
                x, y = x+last_dx, y+last_dy
            last_dx, last_dy = dx, dy
                

    def random_walls(self, count):
        for _ in range(count):
            x = randrange(0, self.stage.width)
            y = randrange(0, self.stage.height)
            self.__wall_at(x, y)

    def find_empty_position(self):
        for _ in range(100):
            x = randrange(1, self.stage.width - 1)
            y = randrange(1, self.stage.height - 1)
            if not self.stage.check_collision(x, y):
                return x, y
        return None

    def generate(self, walks=None, random_walls_count=None, enemies=None, can_stack=False, player=None):
        self.perimeter()
        if walks is not None:
            if walks['type'] == 'random':
                for _ in range(walks['count']):
                    x, y = self.find_empty_position()
                    if x is not None and y is not None:
                        self.random_walk(x, y, walks['steps'])
            elif walks['type'] == 'manual':
                for i in range(len(walks['list'])):
                    if walks['list'][i]['x'] is not None and walks['list'][i]['y'] is not None:
                        self.random_walk(walks['list'][i]['x'], walks['list'][i]['y'], walks['list'][i]['steps'])
                    else: 
                        x, y = self.find_empty_position()
                        if x is not None and y is not None:
                            self.random_walk(x, y, walks['steps'])
        if random_walls_count is not None:
            self.random_walls(random_walls_count)
        if player is not None:
            self.stage.add_entity(player)
        if enemies is not None:
            for enemy_type, count in enemies.items():
                self.stage.spawn(enemy_type, count=count, can_stack=can_stack)
        