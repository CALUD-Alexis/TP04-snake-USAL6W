import pygame


class Entity:
    """Classe de base de tout objet du jeu placé sur la grille.

    Une entité possède une position (en cases, pas en pixels) et une couleur.
    Les sous-classes redéfinissent ``_update`` et ``_draw`` (polymorphisme).
    """

    def __init__(self, x, y, color):
        """Crée une entité.

        Args:
            x: colonne de l'entité sur la grille.
            y: ligne de l'entité sur la grille.
            color: couleur RGB sous forme de tuple (r, g, b).
        """
        self._x = x
        self._y = y
        self._color = color
    
    def _update(self, game):
        """Met à jour l'entité à chaque tick. Ne fait rien par défaut.

        Args:
            game: instance de Game, pour accéder à l'état du jeu.
        """
        pass

    def _draw(self, screen):
        """Dessine l'entité comme une case carrée de sa couleur.

        Args:
            screen: surface Pygame sur laquelle dessiner.
        """
        from entities.MovingEntity import MovingEntity  # import local pour éviter l'import circulaire
        size = MovingEntity.CELL_SIZE
        cell = pygame.Rect(self._x * size, self._y * size, size, size)
        pygame.draw.rect(screen, self._color, cell)
