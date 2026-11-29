def generate_id():
    import uuid
    return str(uuid.uuid4())

class Base:
    def __init__(self, x, y, char="?"):
        self.x = x
        self.y = y
        self.char = char
        self.id = generate_id()