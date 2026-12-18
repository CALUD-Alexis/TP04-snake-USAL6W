
class Snake(MovingEntity):
    def __init__(self, x, y):
        super().__init__()
        self._body = [(x, y)]
        self._grow_pending = 0
    
    def update(self):
        if not self.game_over:
            for e in self.entities:
                e.update(self)
    
    def draw(self):
        # Effacer l’image precedente, puis :
        for e in self.entities:
            e.draw(self.screen)
            # Afficher le score et rafraichir la fenetre.