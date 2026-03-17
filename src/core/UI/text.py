import pygame.font
from ...core import GameObject

class Text(GameObject):
    def __init__(self, pos, layer=1000, size=64, style=None, colour=(0,0,0), anchor='center', text = None, func = None):
        super().__init__(pos, layer)
        self.size = size
        self.style = style
        self.colour = colour
        self.anchor = anchor
        self._text = text
        self.connect(func)

    def connect(self, func):
        self._text_func = func

    @property
    def text(self):
        if self._text is not None:
            return self._text
        elif self._text_func is not None:
            return self._text_func()
        else:
            return 'TEXT'
        
    @text.setter
    def text(self, value):
        self._text = value
        
    def render_text(self):
        assert pygame.font, 'Pygame fonts not loaded!'
        self.font = pygame.font.Font(self.style, self.size)
        self.surf = self.font.render(self.text, True, self.colour)

    def draw(self, camera): 
        self.render_text()
        rect = self.surf.get_rect(**{self.anchor: self.pos})
        camera.canvas.blit(self.surf, rect)
