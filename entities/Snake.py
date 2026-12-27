import pygame
from entities.MovingEntity import MovingEntity
from settings import GRID_HEIGHT, GRID_WIDTH

class Snake(MovingEntity):
    def __init__(self, x, y):
        super().__init__(x, y, (0, 255, 0))
        self.__body = [(x, y)]
        self.__grow_pending = 2
        self.__turned = False


    def head(self):
        return self.__body[0]

    def body(self):
        return tuple(self.__body)

    def grow(self, n=1):
        self.__grow_pending += n
    
    def set_direction(self, dx, dy):
        if not self.__turned and self._dx != dx and self._dy != dy:
            self._dx = dx
            self._dy = dy
            self.__turned = True


    def _update(self, game):
        self.__turned = False
        x, y = self.__body[0]
        new_x, new_y = x + self._dx, y + self._dy

        if self.__grow_pending == 0:
            obstacles = self.__body[:-1]
        else:
            obstacles = self.__body 

        if (new_x, new_y) in obstacles or new_x < 0 or new_x >= GRID_WIDTH or new_y < 0 or new_y >= GRID_HEIGHT:
            game.lose()
            return
        
        self.__body.insert(0, (new_x, new_y))

        if (new_x, new_y) == game.food().pos():
            game.add_point()
            if not game.food().respawn(self.__body):
                game.win()
        elif self.__grow_pending > 0:
            self.__grow_pending -= 1
        else:
            self.__body.pop()

    
    def _draw(self, screen):
        for x, y in self.__body:
            cell = pygame.Rect(x * self.CELL_SIZE, y * self.CELL_SIZE, self.CELL_SIZE, self.CELL_SIZE)
            pygame.draw.rect(screen, self._color, cell)