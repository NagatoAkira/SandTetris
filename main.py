import pygame
import sys
import asyncio

from animator import Animator
from game import Game

pygame.init()
pygame.display.set_caption("Sand Tetris")

screen_size = (60, 100)
chunk_size = 5
color_amount = 2 # Now max color amount is 3
game = Game(screen_size[0], screen_size[1], chunk_size, color_amount)

pixel_size = (6,6)
animator = Animator(game,pixel_size)

clock = pygame.time.Clock()
# Main game loop
async def main():
    running = True
    while running:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    await game.move(1)
                if event.key == pygame.K_LEFT:
                    await game.move(-1)
                if event.key == pygame.K_UP:
                    await game.rotate(1)
            if event.type == pygame.KEYUP:
                await game.stop()


        await animator.update()
        await game.update()

        if(await game.isGameOver()):
            running = False

        clock.tick(60)

if __name__ == "__main__":
    asyncio.run(main())

# Quit Pygame
pygame.quit()
sys.exit()
