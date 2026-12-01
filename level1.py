import pygame

def level1():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Level 1: Chase The Cheese")
    pygame.mouse.set_visible(False)
    clock = pygame.time.Clock()

    mouse = pygame.Rect(0, 0, 20, 20)
    return True
