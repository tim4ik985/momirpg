from objects.player import Player
from objects.wall import Wall
from engine.stage import Stage
from render.renderer import Renderer
from engine.lvl_generator import Generator

from time import sleep
from os import system

def main():
    system('cls')

    stage = Stage(60, 20)
    generator = Generator(stage)
    renderer = Renderer()

    generator.generate(walks={'type': 'random', 'count': 15, 'steps': 10}, random_walls_count=50, 
                       enemies={'Skeleton': 10, 'Goblin': 15}, can_stack=False, 
                       player=Player(stage, 1, 1, max_hp=100, lvl=1, name="Hero"))

    while True:
        stage.tick()

        renderer.print_stage(stage)

        sleep(0.1)

if __name__ == "__main__":
    main()