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

**1. Quels sont les rôles respectifs de Snake, Food et Game ?**
`Snake` gère son corps, sa direction, sa croissance et détecte ses collisions (murs, corps) quand il se déplace. `Food` connaît sa position et sait se replacer sur une case libre. `Game` initialise Pygame, possède le serpent et la nourriture, lit les événements clavier, appelle `update` / `draw` sur chaque entité, et gère le score et les états (en jeu, GAME OVER, victoire).

**2. Donnez un exemple où l'accès direct à `snake._body` casse le jeu.**
Si `Game` faisait `self.snake._body.clear()`, l'appel suivant à `head()` (`self._body[0]`) lèverait une `IndexError` et le jeu planterait. Autre exemple : `snake._body.append((0, 0))` ajoute un segment qui n'est pas collé au reste du corps, donc le serpent devient invalide (collision fantôme, longueur fausse). C'est pour ça que `body()` renvoie un tuple : on peut lire le corps sans pouvoir le modifier.

**3. Quelle interface partagent Food et Snake ? Où est le polymorphisme ?**
Les deux héritent d'`Entity` et exposent `update(game)` et `draw(screen)`. Le polymorphisme est dans `Game.update()` et `Game.draw()` : la boucle `for e in self.entities: e.update(self)` appelle la même méthode sur chaque objet, et c'est la classe réelle de l'objet (`Snake` ou `Food`) qui décide de ce qui se passe, sans que `Game` ait à tester son type.

**4. Pourquoi `Food.update()` existe-t-elle si Food est immobile ?**
Pour respecter l'interface commune d'`Entity`. `Game` peut ainsi appeler `update` sur toutes les entités sans cas particulier. `Food` hérite simplement de la version d'`Entity`, qui ne fait rien. Si un jour la nourriture devait bouger ou disparaître après un délai, il suffirait de redéfinir cette méthode.

**5. Quelles responsabilités sont factorisées par MovingEntity ?**
Tout ce qui concerne une entité qui se déplace sur la grille : la direction (`_dx`, `_dy`, initialisée vers la droite), la validation d'un changement de direction, et les réglages communs aux entités mobiles (taille de case, vitesse). Une autre entité mobile (un ennemi par exemple) pourrait en hériter sans dupliquer ce code.

**6. Pourquoi `CELL_SIZE` et `DEFAULT_SPEED` sont-ils des attributs de classe ?**
Parce que ces valeurs sont les mêmes pour toutes les entités : la grille est unique et le jeu a une seule vitesse. Avec un attribut de classe, la valeur est stockée une seule fois et partagée par toutes les instances. Si on la change avec une méthode de classe avant de créer le jeu, toutes les entités la voient. Un attribut d'instance permettrait à deux entités d'avoir des tailles de case différentes, ce qui n'a pas de sens sur une même grille.

**7. Donnez un exemple de valeur refusée par `set_cell_size()`.**
`set_cell_size(30)` est refusée : 600 est divisible par 30, mais pas 400 (400 / 30 = 13,33), donc la grille ne tomberait pas juste. Sont aussi refusées : `4` et `60` (hors de l'intervalle 5–50), `20.0` ou `"20"` (pas un entier).

**8. Pourrait-on éviter l'héritage ici ? Expliquez le compromis.**
Oui. On pourrait se reposer sur le *duck typing* (il suffit que `Snake` et `Food` aient chacun `update` et `draw`), ou utiliser la composition (un objet `Movement` contenu dans `Snake`). L'héritage rend l'interface commune explicite et évite de dupliquer le code de direction, mais il crée un couplage fort : modifier `Entity` ou `MovingEntity` impacte toutes les sous-classes, et la hiérarchie est plus rigide si les besoins changent. Pour un petit jeu comme celui-ci, l'héritage reste simple et lisible. La composition devient plus intéressante quand les comportements se combinent (une entité qui bouge *et* tire *et* clignote, par exemple).

## Sources

- https://www.pygame.org/docs/
- https://www.geeksforgeeks.org/python/python-display-text-to-pygame-window/
