import math
import pygame
from noise import pnoise2, pnoise3

from ..core import GameObject, Vector2, multiply

class Panel(GameObject):
    def __init__(self, layer, color=(0, 0, 0), rect=None):
        super().__init__(Vector2(0, 0), layer)
        self.color = color
        self.rect = rect
    
    def draw(self, camera):
        camera.canvas.fill(self.color, self.rect)


class NoisePanel(GameObject):
    def __init__(self, layer, res, color, base, contrast, scale, spd):
        super().__init__(Vector2(0, 0), layer)
        self.surface = pygame.Surface(res)
        self.res = res
        self.color = color
        self.base = base
        self.contrast = contrast
        self.scale = scale
        self.spd = spd
        self.phase = 0

    def update(self, dt):
        self.phase += dt

    def draw(self, camera):
        # Warning: this code is purpusefully inefficient. A proper implementation would use shaders.        
        resx, resy = map(int, self.res)
        for cx in range(resx): # in screen coords
            for cy in range(resy): 
                
                spos = multiply(camera.res, (cx / resx, cy / resy)) # from canvas to screen space
                wpos = camera.screen_to_world_point(spos)
                x = self.scale * (wpos.x)
                y = self.scale * (wpos.y)
                z = self.spd * self.phase

                # perlin noise, val in [-1, 1]
                val = pnoise2(x, y)
                val += 0.7 * pnoise3(
                    2*x, 2*y, z,
                    octaves=3, 
                    persistence=0.5, 
                    lacunarity=2.0, 
                    repeatx=1024, 
                    repeaty=1024, 
                    base=0
                )

                intensity = self.base + self.contrast * (val + 1.0) * 0.5

                clamp255 = lambda x : pygame.math.clamp(x, 0, 255)
                
                col = pygame.Vector3(*self.color) * intensity
                col = tuple(map(clamp255, col))
                
                self.surface.set_at((cx, cy), col)
                
        scaled = pygame.transform.smoothscale(self.surface, camera.canvas.get_size())
        camera.canvas.blit(scaled, (0, 0))