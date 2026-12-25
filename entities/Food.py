from entities.Entity import Entity
from random import choice
from settings import GRID_HEIGHT, GRID_WIDTH


class Food(Entity):
    def __init__(self):
        super().__init__(0, 0, (255, 0, 0))

    
    def respawn(self, occupied):

        cells = []
        x = 0

        while x < GRID_WIDTH:
            y = 0
            while y < GRID_HEIGHT:
                if (x, y) not in occupied:
                    cells.append((x, y))
                y += 1
            x += 1
        if not cells:
            self.x, self.y = None, None
            return False
    
        self.x, self.y = choice(cells)
        return True


    def pos(self):
        if self.x is None:
            return None
        return (self.x, self.y)


    def draw(self, screen):
        if self.x is None:
            return
        super().draw(screen)