import random
import math

from ..core import Collider, GameObject, Game
from ..player.base import Player


class Food(GameObject):
    def __init__(self, pos, radius=5, layer = 0):
        super().__init__(pos, layer=layer)
        self.radius = radius
        self.collider = FoodCollider(self, radius)

    def draw(self, camera):
        camera.draw_circle(self.pos, self.radius, "yellow")

class FoodCollider(Collider):
    def __init__(self, owner, radius):
        super().__init__(owner, radius)

    def on_collider_enter(self, other):
        player = other.owner
        if isinstance(player, Player):
            player.stats.score += 1
            player.stats.restore_hunger(0.1)          
            world = Game.instance.world
            world.unregister(self.owner)

class FoodGenerator(GameObject):
    def __init__(self, pos, count, radius):
        super().__init__(pos)
        self.objs = []
        self.count = count
        self.radius = radius

    def create(self):
        for _ in range(self.count):
            self.spawn()

    def update(self, dt):
        self.objs = [obj for obj in self.objs if not obj.destroyed]

        while len(self.objs) < self.count:
            self.spawn()

    def spawn(self):
        world = Game.instance.world
        
        r     = math.sqrt(random.uniform(0, 1)) * self.radius
        theta = random.uniform(0, math.tau)

        x = r * math.cos(theta)
        y = r * math.sin(theta)

        obj = Food((x, y))

        self.objs.append(obj)
        world.register(obj)