from objects.wall import Wall
from objects.entity import Entity

class Stage:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.entities = []
        self.walls = self.__generate_walls()

    def __generate_walls(self):
        walls = []
        for x in range(self.width):
            walls.append(Wall(x, 0))  # Top wall
            walls.append(Wall(x, self.height - 1))  # Bottom wall
        for y in range(self.height):
            walls.append(Wall(0, y))  # Left wall
            walls.append(Wall(self.width - 1, y))  # Right wall
        return walls

    def add_entity(self, entity):
        if entity not in self.entities and isinstance(entity, Entity) and entity not in self.entities:
            self.entities.append(entity)

    def add_wall(self, wall):
        if wall not in self.walls and isinstance(wall, Wall):
            self.walls.append(wall)

    def remove_entity(self, entity):
        if entity in self.entities:
            self.entities.remove(entity)

    def remove_wall(self, wall):
        if wall in self.walls:
            self.walls.remove(wall)

    def check_collision(self, x, y):
        if x < 0 or x >= self.width or y < 0 or y >= self.height:
            return True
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