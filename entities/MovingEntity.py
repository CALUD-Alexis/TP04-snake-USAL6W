from entities.Entity import Entity



class MovingEntity(Entity):
    CELL_SIZE = 20
    DEFAULT_SPEED = 10

    def __init__(self):
        self._dx = self.CELL_SIZE
        self._dy = 0
    
    
    def set_direction(self, dx, dy):
        if (dx, dy in [
            (self.CELL_SIZE, 0),
            (-self.CELL_SIZE, 0),
            (0, self.CELL_SIZE),
            (0, -self.CELL_SIZE)]):
            
            self._dx = dx
            self._dy = dy
        