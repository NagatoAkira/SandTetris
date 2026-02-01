import pygame
import numpy as np
from utils import colors
from game import Game

class Animator:
    def __init__(self,game:Game, pixel_size:tuple):
        self.game = game

        self.screen_size = self.game.draw().shape
        self.pixel_size = pixel_size

        global colors
        self.colors = (None,
                       colors.get('red'),
                       colors.get('green'),
                       colors.get('blue'))

        self.screen = pygame.display.set_mode((self.screen_size[0]*pixel_size[0],
                                              self.screen_size[1]*pixel_size[1]))
        self.clock = pygame.time.Clock()
    async def fill(self,x:int,y:int,color:tuple):
        # Fill Only One Cell In Game Area
        if color is None:
            return

        size = self.pixel_size
        pygame.draw.rect(self.screen, color, (x,y,size[0],size[1]))
    async def draw_process(self,x:int,y:int):
        # Process full work of animation in loop to use less resources
        frame = self.game.draw()
        color = self.colors[int(frame[x,y])%len(self.colors)]


        x *= self.pixel_size[0]
        y *= self.pixel_size[1]

        await self.fill(x, y, color)
    async def draw(self):
        # Final Draw Full Scene
        global colors
        screen_size = self.screen_size
        for x in range(screen_size[0]):
            for y in range(screen_size[1]):
                await self.draw_process(x,y)
    def clear(self):
        # Clear Game Frame For Updating Itself
        global colors
        self.screen.fill(colors.get('background'))
    async def update(self):
        # Final Render
        self.clear()
        await self.draw()
        pygame.display.update()