import pygame


class Entity:
    def __init__(self, x, y, color):
        self._x = x
        self._y = y
        self._color = color
    
    def _update(self, game):
        pass

    def _draw(self, screen):
        from entities.MovingEntity import MovingEntity  # import local pour éviter l'import circulaire
        size = MovingEntity.CELL_SIZE
        cell = pygame.Rect(self._x * size, self._y * size, size, size)
        pygame.draw.rect(screen, self._color, cell)