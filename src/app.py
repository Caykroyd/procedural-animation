from .core import Game, Vector2, SmoothCameraFollow, Text, ProgressBar
from .player import Softbody, Snek, SimplePlayer, PlayerStats
from .environment.food import FoodGenerator
from .rendering import Panel, NoisePanel

class App:
    def build_game(self):
        game = Game(resolution=(1280, 720), fps=60, name='Procedural Animation')

        def game_over():
            print('Game Over!')
            
            # To do: 
            # - create a new Scene
            # - disable game objects

            game.world.register(Panel(
                layer=10000,
                color=(0, 0, 0)
            ))
            game.world.register(Text(
                pos = game.camera.canvas.get_rect().center,
                layer=10000, 
                size=256, 
                style=None, 
                colour=(255, 255, 255), 
                anchor='center', 
                text = 'Game Over!'
            ))

        stats = game.world.register(PlayerStats(
            hunger_spd = 0.05,
            on_starve=game_over
        ))
        
        # player = \
        # game.world.register(SimplePlayer(
        #     Vector2(0, 0),
        #     game.input,
        #     stats,
        #     spd=300,
        #     radius=20
        # ))

        # player = \
        # game.world.register(Snek(
        #     Vector2(0, 0),
        #     game.input,
        #     stats,
        #     spd=200,
        #     pts=20,
        #     thickness=[32, 28, 20, 20, 20, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6],
        # ))

        player = \
        game.world.register(Softbody(
            Vector2(0, 0),
            game.input, 
            stats,
            spd=300, 
            puffiness=2
        ))

        game.world.register(SmoothCameraFollow(
            game.camera,
            player,
            speed=0.35
        ))

        game.world.register(NoisePanel(
            layer=-1000,
            res=(128, 72),
            color=(101, 153, 5), #(147, 84, 255),
            base=-0.1,
            contrast=1,
            scale=2e-3,
            spd=0.5
        ))

        game.world.register(FoodGenerator(
            Vector2(0, 0), 
            count = 200,
            radius = 2000
        ))

        game.world.register(Text(
            (100, 100), 
            size=128, 
            style=None, 
            colour=(255, 219, 87),
            anchor='topleft', 
            func = lambda : f'Score: {stats.score}'
        ))
        
        game.world.register(ProgressBar(
            (100, 300),
            width = 512, 
            height = 64, 
            bg_color = (255, 255, 255), 
            fg_color = (235, 64, 52), 
            border_radius = 10,
            progress_func = lambda : stats.hunger
        ))
        game.world.register(Text(
            (356, 332), 
            layer=1001,
            size=64, 
            style=None, 
            colour=(0, 0, 0),
            anchor='center', 
            text = 'hunger'
        ))

        self.game = game

    def run(self):
        self.game.run()
