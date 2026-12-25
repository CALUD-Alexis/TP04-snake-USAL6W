import pygame
from entities.MovingEntity import MovingEntity
from settings import CELL_SIZE, GRID_HEIGHT, GRID_WIDTH

class Snake(MovingEntity):
    def __init__(self, x, y):
        self.color = (0, 255, 0)
        super().__init__(x, y, self.color)
        self._body = [(x, y)]
        self._grow_pending = 2
        self._turned = False


    def head(self):
        return self._body[0]
    

    def body(self):
        return tuple(self._body)

    
    def grow(self, n=1):
        self._grow_pending += n

    
    def set_direction(self, dx, dy):
        if not self._turned and self._dx != dx and self._dy != dy:
            self._dx = dx
            self._dy = dy
            self._turned = True


    def update(self, game):
        self._turned = False
        x, y = self._body[0]
        new_x, new_y = x + self._dx, y + self._dy

        if self._grow_pending == 0:
            obstacles = self._body[:-1]
        else:
            obstacles = self._body 

        if (new_x, new_y) in obstacles or new_x < 0 or new_x >= GRID_WIDTH or new_y < 0 or new_y >= GRID_HEIGHT:
            game.life = False
            return
        
        self._body.insert(0, (new_x, new_y))

        if (new_x, new_y) == game.food.pos():
            game.score += 1
            if not game.food.respawn(self._body):
                game.victory = True
        elif self._grow_pending > 0:
            self._grow_pending -= 1
        else:
            self._body.pop()

    
    def draw(self, screen):
        for x, y in self._body:
            cell = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, self.color, cell)