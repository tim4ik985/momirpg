from objects.entity import Entity
from objects.enemy import Enemy
from objects.player import Player
from objects.wall import Wall
from engine.stage import Stage
from render.renderer import Renderer

from random import choice
from time import sleep

from os import system
system('cls')

def main():
    stage = Stage(60, 20)

    wall1 = Wall(5, 5)
    wall2 = Wall(3, 8)
    stage.add_wall(wall1)
    stage.add_wall(wall2)

    renderer = Renderer()

    player = Player(stage, 1, 1, max_hp=100, lvl=1, name="Hero", char="@")
    stage.add_entity(player)
    enemy = Enemy(stage, 5, 5, max_hp=50, lvl=1, name="Goblin", char="G")
    stage.add_entity(enemy)

    while True:

        dx = choice([-1, 0, 1])
        dy = choice([-1, 0, 1])
        enemy.move(dx, dy)
        player.tick()

        renderer.print_stage(stage)

        sleep(0.1)

if __name__ == "__main__":
    main()