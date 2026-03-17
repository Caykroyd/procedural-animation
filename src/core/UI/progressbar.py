import pygame

from ...core import GameObject

class ProgressBar(GameObject):
    def __init__(self, pos, layer = 1000, width = 512, height = 64, bg_color = (255, 255, 255), fg_color = (100, 100, 100), border_radius = 10, progress_func = lambda : 1):
        super().__init__(pos, layer)
        self.width = width
        self.height = height
        self.bg_color = bg_color
        self.fg_color = fg_color
        self.border_radius = border_radius
        self.connect(progress_func)

    def connect(self, func):
        self._progress_func = func

    @property
    def progress(self):
        return pygame.math.clamp(self._progress_func(), 0, 1)

    def draw(self, camera):
        bg_rect = pygame.Rect(*self.pos, self.width, self.height)
        fg_rect = pygame.Rect(*self.pos, self.progress * self.width, self.height)
        pygame.draw.rect(camera.canvas, self.bg_color, bg_rect, border_radius = self.border_radius)
        pygame.draw.rect(camera.canvas, self.fg_color, fg_rect, border_radius = self.border_radius)