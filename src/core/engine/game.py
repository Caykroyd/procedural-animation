import pygame

from ..input import Input
from ..maths.vector import Vector2

from .camera import Camera
from .world import World

class Game:
    instance = None
    def __init__(self, resolution, fps: int, name = 'Game'):
        assert Game.instance is None, "Game initialized twice!"
        Game.instance = self

        self.res = Vector2(*resolution)
        self.fps = fps

        pygame.init()
        pygame.display.set_caption(name)
        self.screen = pygame.display.set_mode(self.res, pygame.RESIZABLE)
        self.canvas = pygame.Surface((int(4 * self.res.x), int(4 * self.res.y)))
        self.camera = Camera(self.canvas, Vector2(0, 0), self.res, 4 * self.res)
        self.clock = pygame.time.Clock()
        self.dt = 0.0
        self.running = True
        self.input = Input()
        self.world = World(self)
        self.objs = self.world.objs

    def quit(self):
        pygame.quit()

    def update(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

        self.input.update(self.dt)
        self.world.update(self.dt)

    def physics(self):
        self.world.physics()

    def draw(self):
        self.canvas.fill("grey")
        self.world.draw(self.camera)

        size = pygame.display.get_surface().get_size()
        canvas = pygame.transform.smoothscale(self.canvas, size)
        self.screen.blit(canvas, (0, 0))

        pygame.display.flip()

    def run(self):
        while self.running:
            self.update()
            self.physics()
            self.draw()
            self.dt = self.clock.tick(self.fps) / 1000
        self.quit()
