import os

class Renderer:
    def __init__(self):
        self.screen = None

    def __render(self, stage):
        self.screen = []
        for y in range(stage.height):
            row = []
            for x in range(stage.width):
                obj = stage.get_object_at(x, y)
                if obj:
                    if obj.char == '#':
                        row.append('##')
                    else:
                        row.append(obj.char+' ')
                else:
                    row.append('  ')
            self.screen.append(row)

    def print_stage(self, stage):
        self.__render(stage)
        output = ""
        for x in range(len(self.screen)):
            for y in range(len(self.screen[x])):
                if self.screen[x][y]:
                    output += self.screen[x][y]
                else:
                    output += ' '
            output += '\n'
        os.system('cls' if os.name == 'nt' else 'clear')
        print(output)