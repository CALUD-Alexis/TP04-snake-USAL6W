import pygame
from settings import CELL_SIZE


class Entity:
    def __init__(self, x, y, color):
        self._x = x
        self._y = y
        self._color = color
    
    def _update(self, game):
        pass

    def _draw(self, screen):
        cell = pygame.Rect(self._x * CELL_SIZE, self._y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, self._color, cell)