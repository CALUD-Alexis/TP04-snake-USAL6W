from entities.Entity import Entity

class MovingEntity(Entity):
    """Entité capable de se déplacer, avec une direction (_dx, _dy).

    Contient aussi la configuration partagée du jeu :
    ``DEFAULT_SPEED`` (ticks par seconde) et ``CELL_SIZE`` (taille d'une case en pixels).
    """

    DEFAULT_SPEED = 10
    CELL_SIZE = 20

    @classmethod
    def set_cell_size(cls, size):
        """Modifie la taille d'une case (en pixels).

        Args:
            size: nouvelle taille, entier strictement positif.

        Raises:
            ValueError: si ``size`` n'est pas un entier positif.
        """
        if not isinstance(size, int) or size <= 0:
            raise ValueError("La taille d'une case doit être un entier positif")
        MovingEntity.CELL_SIZE = size

    def __init__(self, x, y, color):
        """Crée une entité mobile, orientée vers la droite au départ.

        Args:
            x: colonne de départ.
            y: ligne de départ.
            color: couleur RGB (r, g, b).
        """
        super().__init__(x, y, color)
        self._dx = 1
        self._dy = 0
