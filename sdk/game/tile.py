fills = {
    "L_h": [
        [1, 0, 0],
        [1, 1, 1]
    ],
    "L_v": [
        [1, 1],
        [1, 0],
        [1, 0]
    ],
    "T_v": [
        [1, 0],
        [1, 1],
        [1, 0]
    ],
    "T_h": [
        [1, 1, 1],
        [0, 1, 0]
    ],
    "Box_1": [
        [1]
    ],
    "Box_2": [
        [1, 1],
        [1, 1]
    ],
    "Box_3": [
        [1, 1, 1],
        [1, 1, 1],
        [1, 1, 1]
    ],
    "Stair-v": [
        [0, 1],
        [1, 1],
        [1, 0]
    ],
    "Stair-h": [
        [0, 1, 1],
        [1, 1, 0]
    ],
    "l_2": [
        [1, 1]
    ],
    "l_3": [
        [1, 1, 1]
    ],
    "l_4": [
        [1, 1, 1, 1]
    ]
}

colors = ["red", "green", "blue"]

class tile:
    def __init__(self, filled, color, pos = (0,0), height = 10):
        self.array, self.color, self.pos, self.height = filled, color, pos, height

    def __str__(self):
        return f"tile(array: {self.array}, color: {self.color}, pos:{self.pos}, height: {self.height})"

import random

def random_tile():
    t = tile(
        random.choice(list(fills.items()))[1],
        random.choice(colors)
    )
    t.pos = (
        random.randint(0, 5-len(t.array)),
        random.randint(0, 5-len(t.array[0]))
    )
    t.height = 8
    return t
