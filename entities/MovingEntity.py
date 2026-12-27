from entities.Entity import Entity

class MovingEntity(Entity):
    DEFAULT_SPEED = 10
    CELL_SIZE = 20

    @classmethod
    def set_cell_size(cls, size):
        if not isinstance(size, int) or size <= 0:
            raise ValueError("La taille d'une case doit être un entier positif")
        MovingEntity.CELL_SIZE = size

    def __init__(self, x, y, color):
        super().__init__(x, y, color)
        self._dx = 1
        self._dy = 0