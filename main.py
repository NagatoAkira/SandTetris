import pygame
import sys
import asyncio

from animator import Animator
from game import Game

pygame.init()
pygame.display.set_caption("Sand Tetris")

screen_size = (60, 100)
chunk_size = 4
game = Game(screen_size[0], screen_size[1], chunk_size)

pixel_size = (4,4)
animator = Animator(game,pixel_size)

# Main game loop
async def main():
    running = True
    while running:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.K_RIGHT:
                await game.move(1)
            if event.type == pygame.K_LEFT:
                await game.move(-1)

        await animator.update()
        await game.update()


if __name__ == "__main__":
    asyncio.run(main())

# Quit Pygame
pygame.quit()
sys.exit()
