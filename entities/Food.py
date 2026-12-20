from entities.Entity import Entity
from random import randint
from settings import GRID_HEIGHT, GRID_WIDTH


def random_pos(body):
    x, y = randint(0, GRID_WIDTH - 1), randint(0, GRID_HEIGHT - 1)
    while (x, y) in body:
        x, y = randint(0, GRID_WIDTH - 1), randint(0, GRID_HEIGHT - 1)
    return x, y


class Food(Entity):
    def __init__(self, body):
        x, y = random_pos(body)
        super().__init__(x, y, (255, 0, 0))

    def pos(self):
        return (self.x, self.y)
    
    def eaten(self, body):
        self.x, self.y = random_pos(body)