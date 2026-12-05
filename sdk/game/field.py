class field:
    def __init__(self, size = (5,5), height = 10):
        self.array = [[[0 for _ in range(size[0])] for _ in range(size[1])] for _ in range(height)]
        # default initialize the full space to red
        self.colors = [[["red" for _ in range(size[0])] for _ in range(size[1])] for _ in range(height)]

    def clear_rows(self):
        total = 0
        for z, layer in enumerate(self.array):
            full_rows = [
                y for y, row in enumerate(layer)
                if all(cell != 0 for cell in row)
            ]
            full_columns = [
                x for x in range(len(layer[0]))
                if all(layer[y][x] != 0 for y in range(len(layer)))
            ] if layer else []

            total += len(full_rows) + len(full_columns)

            for y in full_rows:
                layer[y] = [0 for _ in layer[y]]
                self.colors[z][y] = ["red" for _ in self.colors[z][y]]

            for x in full_columns:
                for y in range(len(layer)):
                    layer[y][x] = 0
                    self.colors[z][y][x] = "red"

        return total


    def place(self, _tile):
        layer = self.array[int(round(_tile.height))]
        clayer = self.colors[int(round(_tile.height))]

        for i in range(len(_tile.array)):
            for j in range(len(_tile.array[i])):
                if 0 <= _tile.pos[0] + i < len(layer) and 0 <= _tile.pos[1] + j < len(layer[0]):
                    if _tile.array[i][j]:
                        layer[_tile.pos[0] + i][_tile.pos[1] + j] = _tile.array[i][j]
                        clayer[_tile.pos[0] + i][_tile.pos[1] + j] = _tile.color


    def colliding(self, _tile, height):
        if height <= 0:
            return True

        below_layer = self.array[height - 1]

        for i in range(len(_tile.array)):
            for j in range(len(_tile.array[i])):
                if _tile.array[i][j]:
                    x = _tile.pos[0] + i
                    y = _tile.pos[1] + j
                    if 0 <= x < len(below_layer) and 0 <= y < len(below_layer[0]):
                        if below_layer[x][y]:
                            return True
                    else:
                        return True
        return False

    def predict_tile(self, _tile):
        _tile.height = round(_tile.height)
        while not self.colliding(_tile, _tile.height):
            _tile.height -= 1
        return _tile

    def over(self):
        return any(1 in layer for layer in self.array[len(self.array) - 1])
