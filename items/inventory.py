
class Inventory:
    def __init__(self, items=None, capacity: int = 10):
        self.items = items if items is not None else {}
        self.capacity = capacity

        # {
        #     'name': {'obj': OBJ, 'count': INT}
        # }

    @property
    def weight(self):
        return sum(
            data['obj'].weight * data['count']
            for data in self.items.values()
        )

    def add_item(self, item, count=1):
        if count <= 0:
            return False
        if self.weight + item.weight * count > self.capacity:
            return False
        if item.name in self.items:
            self.items[item.name]['count'] += count
        else:
            self.items[item.name] = {
                'obj': item,
                'count': count
            }

        return True

    def throw_item(self, item_name, count=1):
        if count <= 0:
            return False
        if item_name not in self.items:
            return False
        if self.items[item_name]['count'] < count:
            return False
        self.items[item_name]['count'] -= count
        if self.items[item_name]['count'] == 0:
            del self.items[item_name]
        return True

    def get_item(self, item_name):
        data = self.items.get(item_name)
        return data['obj'] if data else None

    def get_count(self, item_name):
        if item_name in self.items:
            return self.items[item_name]['count']
        return 0

    def has_item(self, item_name, count=1):
        if item_name in self.items:
            return self.items[item_name]['count'] >= count
        return False