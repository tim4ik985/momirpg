from objects.player import Player
from objects.wall import Wall
from engine.stage import Stage
from render.renderer import Renderer

from time import sleep
from os import system

def main():
    system('cls')

    stage = Stage(60, 20)
    renderer = Renderer()

    stage.add_entity(Player(stage, 1, 1, max_hp=100, lvl=1, name="Hero"))

    stage.add_wall(5, 5)
    stage.add_wall(3, 8)

    for _ in range(15):
        stage.spawn('Goblin')
    for _ in range(10):
        stage.spawn('Skeleton')

    tick = 0
    while True:
        tick += 1
        stage.tick(tick)

        renderer.print_stage(stage)

        sleep(0.1)

if __name__ == "__main__":
    main()