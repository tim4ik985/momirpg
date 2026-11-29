import sys


class Renderer:
    def __init__(self):
        self._drawn = False
        self._height = 0

    def __hex_to_rgb(self, hex_color):
        hex_color = hex_color.lstrip("#")
        return tuple(
            int(hex_color[i:i + 2], 16)
            for i in (0, 2, 4)
        )

    def __colorize(self, char, color):
        r, g, b = self.__hex_to_rgb(color)
        return f"\033[38;2;{r};{g};{b}m{char}\033[0m"

    def __render(self, stage):
        lines = []
        for y in range(stage.height):
            row = []
            for x in range(stage.width):
                obj = stage.get_object_at(x, y)
                if obj:
                    char = "##" if obj.char == "#" else (obj.char + " " if len(obj.char) == 1 else obj.char)
                    row.append(self.__colorize(char, obj.color))
                else:
                    row.append("  ")
            lines.append("".join(row))
        return lines

    def print_stage(self, stage):
        frame = self.__render(stage)
        if self._drawn:
            sys.stdout.write(f"\033[{self._height}A")
        for line in frame:
            sys.stdout.write("\r" + line + "\033[K\n")
        sys.stdout.flush()
        self._height = len(frame)
        self._drawn = True