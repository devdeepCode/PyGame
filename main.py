import pygame # type: ignore
import time
import random
pygame.font.init()
HEIGHT=600
WIDTH=600
Window=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("SnakeGame")
Window.fill((185,220,25))
pygame.display.update()

def draw():
    
    pygame.display.update()

def main():
    run=True
    while run:#main game loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run=False
                break
    pygame.quit()

if __name__=='__main__':
    main()
