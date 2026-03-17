from ..core import GameObject, clamp
from .controller import DirectionalController

class PlayerStats(GameObject):
    def __init__(self, hunger_spd, on_starve):
        super().__init__((0, 0))
        self.score = 0
        self.hunger = 1
        self.hunger_spd = hunger_spd
        self.on_starve = on_starve
        self.dead = False

    def update(self, dt):
        self.hunger -= self.hunger_spd * dt
        if self.hunger <= 0 and not self.dead:
            self.on_starve()
            self.dead = True

    def restore_hunger(self, amount):
        self.hunger += amount
        self.hunger = clamp(self.hunger, 0, 1)

class Player(GameObject):
    def __init__(self, pos, input_map, stats, spd):
        super().__init__(pos)
        self.controller = DirectionalController(input_map, spd)
        self.stats = stats

