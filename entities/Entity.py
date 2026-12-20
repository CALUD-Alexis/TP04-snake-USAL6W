import pygame
from settings import CELL_SIZE


class Entity:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
    
    def update(self, game):
        pass

    def draw(self, screen):
        cell = pygame.Rect(self.x * CELL_SIZE, self.y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, self.color, cell)