import sys

import sys

class Renderer:
    def __init__(self):
        self._drawn = False
        self._height = 0

    def __render(self, stage):
        lines = []

        for y in range(stage.height):
            row = []

            for x in range(stage.width):
                obj = stage.get_object_at(x, y)

                if obj:
                    row.append(obj.char * 2 if obj.char == '#' else obj.char + ' ')
                else:
                    row.append('  ')

            lines.append(''.join(row))

        return '\n'.join(lines)

    def print_stage(self, stage):
        frame = self.__render(stage).splitlines()

        if self._drawn:
            sys.stdout.write(f"\033[{self._height}A")

        for line in frame:
            sys.stdout.write("\r" + line + "\033[K\n")

        sys.stdout.flush()

        self._height = len(frame)
        self._drawn = True