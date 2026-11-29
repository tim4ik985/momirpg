from objects.entity import Entity

class Enemy(Entity):
    def __init__(self, stage, x, y, max_hp=50, lvl=1, inv=None, name="Enemy", char="E"):
        super().__init__(stage, x, y, max_hp, lvl, inv, name, char=char)

    def tick(self):
        # Placeholder for enemy behavior logic
        pass

    def __str__(self):
        return f"Enemy(id={self.id}, x={self.x}, y={self.y}, hp={self.hp}/{self.max_hp}, lvl={self.lvl}, inv={self.inv})"