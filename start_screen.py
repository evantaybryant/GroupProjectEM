import pygame
import sys


def start_screen():
    pygame.init()

    screen = pygame.display.set_mode((800, 800))

    button_font = pygame.font.Font(None, 45)

    button_rect = pygame.Rect(0, 0, 250, 80)
    button_rect.center = (400, 400)

    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    return


        screen.fill((245, 235, 210))



        pygame.draw.rect(screen, (170, 110, 45), button_rect, border_radius=15)

        button_text = button_font.render(
            "START GAME", True, (255, 255, 255)
        )
        screen.blit(button_text, button_text.get_rect(center=button_rect.center))

        pygame.display.update()
        clock.tick(30)
