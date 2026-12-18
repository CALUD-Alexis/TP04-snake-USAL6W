
class MovingEntity(Entity):
    CELL_SIZE = 20
    DEFAULT_SPEED = 10

    def __init__(self):
        self._dx = self.CELL_SIZE
        self._dy = 0