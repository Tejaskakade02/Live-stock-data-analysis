class HashMap:
    def __init__(self):
        self.map = {}

    def put(self, key, value):
        self.map[key] = value

    def get(self, key):
        return self.map.get(key, None)

    def update(self, key, value):
        self.map[key] = value

    def items(self):
        return self.map.items()
