from entities.Entity import Entity

class MovingEntity(Entity):
    def __init__(self, x, y, color):
        super().__init__(x, y, color)
        self._dx = 1
        self._dy = 0