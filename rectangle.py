class Rectangle:
    """
    Custom Rectangle class that supports iteration.

    Iteration yields:
        1st → {'length': <value>}
        2nd → {'width': <value>}
    """

    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):
        yield {'length': self.length}
        yield {'width': self.width}


# ── Quick demo ──────────────────────────────────────────────
if __name__ == '__main__':
    rect = Rectangle(10, 5)
    for dimension in rect:
        print(dimension)
    # Output:
    # {'length': 10}
    # {'width': 5}
