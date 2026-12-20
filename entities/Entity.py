import pygame

class Entity:
    def __init__(self, width, height):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        self.clock = pygame.time.Clock()

    def update(self, game):
        pass

    def draw(self, screen):
        pass