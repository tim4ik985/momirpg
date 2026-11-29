from objects.base import Base

class Wall(Base):
    def __init__(self, x, y, color='eeeeee'):
        super().__init__(x, y)
        self.name = "Wall"
        self.char = "#"
        self.color = color