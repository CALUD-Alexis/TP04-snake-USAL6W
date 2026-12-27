import pygame
from entities.MovingEntity import MovingEntity
from settings import GRID_HEIGHT, GRID_WIDTH

class Snake(MovingEntity):
    """Serpent contrôlé par le joueur.

    Le corps est une liste de cases (x, y), la tête en premier.
    Il démarre avec une case et grandit de 2 cases sur ses premiers déplacements.
    """

    def __init__(self, x, y):
        """Crée le serpent (vert) sur la case (x, y).

        Args:
            x: colonne de départ de la tête.
            y: ligne de départ de la tête.
        """
        super().__init__(x, y, (0, 255, 0))
        self.__body = [(x, y)]
        self.__grow_pending = 2
        self.__turned = False


    def head(self):
        """Renvoie la position (x, y) de la tête."""
        return self.__body[0]

    def body(self):
        """Renvoie une copie du corps sous forme de tuple (la liste interne reste privée)."""
        return tuple(self.__body)

    def grow(self, n=1):
        """Ajoute ``n`` cases à faire pousser lors des prochains déplacements.

        Args:
            n: nombre de cases à ajouter (1 par défaut).
        """
        self.__grow_pending += n
    
    def set_direction(self, dx, dy):
        """Change la direction du serpent.

        Le demi-tour est refusé, et un seul changement est accepté par déplacement.

        Args:
            dx: déplacement horizontal (-1, 0 ou 1).
            dy: déplacement vertical (-1, 0 ou 1).
        """
        if not self.__turned and self._dx != dx and self._dy != dy:
            self._dx = dx
            self._dy = dy
            self.__turned = True


    def _update(self, game):
        """Avance le serpent d'une case et gère les collisions et la nourriture.

        - mur ou corps touché : la partie est perdue ;
        - nourriture mangée : +1 au score, le serpent grandit et la nourriture réapparaît
          (victoire si plus aucune case n'est libre) ;
        - sinon la queue avance, sauf s'il reste de la croissance en attente.

        Args:
            game: instance de Game (score, état, nourriture).
        """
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
        """Dessine chaque case du corps du serpent.

        Args:
            screen: surface Pygame sur laquelle dessiner.
        """
        for x, y in self.__body:
            cell = pygame.Rect(x * self.CELL_SIZE, y * self.CELL_SIZE, self.CELL_SIZE, self.CELL_SIZE)
            pygame.draw.rect(screen, self._color, cell)
