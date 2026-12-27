from entities.Entity import Entity
from random import choice
from settings import GRID_HEIGHT, GRID_WIDTH


class Food(Entity):
    """Nourriture que le serpent doit manger.

    Elle apparaît toujours sur une case libre. Si la grille est pleine,
    sa position vaut None et elle n'est plus dessinée.
    """

    def __init__(self):
        """Crée la nourriture (rouge) en (0, 0) ; appeler ``respawn`` pour la placer."""
        super().__init__(0, 0, (255, 0, 0))

    
    def respawn(self, occupied):
        """Place la nourriture au hasard sur une case non occupée.

        Args:
            occupied: ensemble des cases (x, y) déjà prises (le corps du serpent).

        Returns:
            True si une case libre a été trouvée, False si la grille est pleine.
        """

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
            self._x, self._y = None, None
            return False
    
        self._x, self._y = choice(cells)
        return True


    def pos(self):
        """Renvoie la position (x, y) de la nourriture, ou None si elle n'est pas placée."""
        if self._x is None:
            return None
        return (self._x, self._y)


    def _draw(self, screen):
        """Dessine la nourriture, sauf si elle n'a pas de position.

        Args:
            screen: surface Pygame sur laquelle dessiner.
        """
        if self._x is None:
            return
        super()._draw(screen)
