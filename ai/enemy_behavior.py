from random import choice

class EnemyBehavior:
    def __init__(self, enemy):
        self.enemy = enemy

    def tick(self, tick_num, stage):
        if self.enemy.enemy_type == "Passive":
            if tick_num % self.enemy.tickrate == 0:
                dx = choice([-1, -0.5, 0, 0.5, 1])
                dy = choice([-1, -0.5, 0, 0.5, 1])
                self.enemy.move(dx, dy)
        elif self.enemy.enemy_type == "Agressive":
            if tick_num % self.enemy.tickrate == 0:
                players = stage.get_players()
                if players:
                    closest_player = min(players, key=lambda p: (p.x - self.enemy.x) ** 2 + (p.y - self.enemy.y) ** 2)
                    if (closest_player.x - self.enemy.x) ** 2 + (closest_player.y - self.enemy.y) ** 2 <= self.enemy.vision_range ** 2:
                        dx = 1 if closest_player.x > self.enemy.x else -1 if closest_player.x < self.enemy.x else 0
                        dy = 1 if closest_player.y > self.enemy.y else -1 if closest_player.y < self.enemy.y else 0
                        self.enemy.move(dx, dy)
                    else:
                        dx = choice([-0.5, 0, 0.5])
                        dy = choice([-0.5, 0, 0.5])
                        self.enemy.move(dx, dy)
                else:
                    dx = choice([-0.5, 0, 0.5])
                    dy = choice([-0.5, 0, 0.5])
                    self.enemy.move(dx, dy)