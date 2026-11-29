import keyboard as kb
from objects.entity import Entity
from objects.wall import Wall

class Player(Entity):
    def __init__(self, stage, x, y, max_hp=100, lvl=1, inv=None, name="Player", char="@/", color="#55ff55", collisions=Wall, tickrate=1):
        super().__init__(stage, x, y, max_hp, lvl, inv, name, char, color, collisions, tickrate)

    def tick(self, tick_num):
        if tick_num % self.tickrate == 0:
            curr_move = self.__check_move()
            self.move(dx=curr_move["dx"], dy=curr_move["dy"])

    def __check_move(self):
        x, y = 0, 0
        if kb.is_pressed('w'): y -= 1
        if kb.is_pressed('s'): y += 1
        if kb.is_pressed('a'): x -= 1
        if kb.is_pressed('d'): x += 1
        return {"dx": x, "dy": y}