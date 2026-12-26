# TP04 – Snake en Pygame

USAL6W – Programmation orientée objet – IPST-CNAM 2026-2027

## Utilisation de l'IA

- **Code du jeu** (`main.py`, `settings.py`, `entities/`) : écrit par moi, sans code généré par IA.
  Pendant tout le développement, j'ai utilisé une IA (Claude) comme support : je lui posais des
  questions (fonctionnement de Pygame, gestion des événements, collisions, organisation des classes),
  puis j'écrivais et j'adaptais le code moi-même.
- **Tests** (`tests/test_snake.py`) : générés par IA. Le fichier est marqué par `####### CODE IA #######`.
- **Ce README** : rédigé avec l'aide de l'IA.

## Lancement

Prérequis : Python 3.12 (ou plus récent).

```bash
git clone <url-du-depot>
cd snake
python -m venv env
source env/bin/activate          # Windows : env\Scripts\activate
python -m pip install -r requirements.txt
python main.py
```

Le jeu doit être lancé **depuis la racine du projet**, car les polices sont chargées par un chemin relatif (`font/...`).

## Commandes

| Touche | Action |
|---|---|
| Flèches ou Z / Q / S / D | Changer de direction |
| Échap ou fermeture de la fenêtre | Quitter |
| Y (écran de fin) | Recommencer |
| N (écran de fin) | Quitter |

## Règles

- Le serpent avance automatiquement d'une case à chaque tick (10 déplacements par seconde).
- Grille de 30 × 20 cases de 20 pixels (fenêtre de 600 × 400).
- Manger la nourriture : score +1 et longueur +1 dès ce déplacement.
- Toucher un mur ou son propre corps : **GAME OVER**.
- Grille entièrement remplie : **victoire**.
- La nourriture n'apparaît jamais sur le corps du serpent.
- Le demi-tour est interdit, et un seul changement de direction est pris en compte par déplacement.
- Après un GAME OVER ou une victoire, les entités ne sont plus mises à jour.

## Architecture

```
Entity : update(game), draw(screen)
 ├── MovingEntity  (direction _dx, _dy)
 │    └── Snake
 └── Food
Game contient Snake et Food (composition) et orchestre la boucle.
```

- `settings.py` : constantes (taille de case, vitesse, dimensions de la grille et de la fenêtre).
- `entities/Game.py` : initialisation de Pygame, boucle `handle_events` → `update` → `draw`, états (`life`, `victory`), score.
- `entities/Snake.py` : corps, déplacement, croissance, collisions.
- `entities/Food.py` : position et réapparition sur une case libre.

## Tests

Les tests utilisent `unittest` (bibliothèque standard, aucune dépendance en plus) et tournent sans fenêtre (`SDL_VIDEODRIVER=dummy`).

```bash
python -m unittest discover -s tests -v
```

Ce qui est testé (17 tests) :

- déplacement d'une case par tick, changement de direction, un seul virage par tick ;
- demi-tour refusé ;
- `body()` renvoie un tuple (copie), pas la liste interne ;
- nourriture mangée : +1 au score et +1 à la longueur sur le même déplacement ;
- nourriture toujours hors du corps après réapparition ;
- collision avec le mur (le corps reste valide) et avec le corps ;
- la tête peut prendre la case libérée par la queue ;
- grille pleine : `respawn` renvoie `False` sans boucle infinie, et la partie passe en victoire ;
- état stable après GAME OVER ;
- fermeture propre (événement QUIT, touche Échap) et redémarrage avec Y.

## Limites

- Les positions sont stockées en **coordonnées de grille** (une case = 1) et converties en pixels au moment de dessiner. Le sujet prévoit des positions en pixels (coin supérieur gauche de la case).
- `CELL_SIZE` et `DEFAULT_SPEED` sont des constantes de `settings.py`, pas encore des attributs de classe de `MovingEntity`. Les méthodes de réglage `set_cell_size` / `set_speed` ne sont pas implémentées.
- `set_direction` ne lève pas de `ValueError` sur une direction invalide et ne renvoie pas de booléen. Le demi-tour est aussi refusé quand le serpent ne fait qu'un segment.
- Le serpent démarre avec une croissance en attente de 2 segments.
- Le jeu doit être lancé depuis la racine du projet (chemins relatifs des polices).

## Améliorations possibles

- Passer aux positions en pixels et déplacer les réglages dans `MovingEntity` (attributs de classe + méthodes de classe validées).
- Respecter le contrat complet de `set_direction` (`ValueError`, `True` / `False`).
- Chemins de polices construits à partir de `__file__`.
- Bonus : pause, grille affichée, écran de menu, obstacles, meilleur score.

## Réponses aux questions

### 1
Les rôles de Snake, Food et Game sont assez explicite snake herite de Entity ce que permet de créer le fonctionnement du serpent. Food herite aussi de Entity et sert a créer les differente fonctionnalité de la nouriture. Enfin Game permet de recueillir tout les mcanique de jeu en utilisant les autres class.

## Sources

- https://www.pygame.org/docs/
- https://www.geeksforgeeks.org/python/python-display-text-to-pygame-window/
