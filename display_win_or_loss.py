
import pygame


def display_loss_screen():
    pygame.init()

    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Game Over")

    font = pygame.font.Font(None, 80)
    small_font = pygame.font.Font(None, 36)

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((30, 30, 30))

        lose_text = font.render("YOU LOST!", True, (255, 50, 50))
        screen.blit(lose_text, (270, 220))

        instruction = small_font.render("Close the window to exit", True, (255, 255, 255))
        screen.blit(instruction, (265, 320))

        pygame.display.update()



def display_win_screen():
    pygame.init()

    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Victory!")

    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 80)
    small_font = pygame.font.Font(None, 36)

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((30, 30, 30))

        win_text = font.render("YOU WIN!", True, (50, 255, 50))
        screen.blit(win_text, (285, 220))

        instruction = small_font.render("Close the window to exit", True, (255, 255, 255))
        screen.blit(instruction, (265, 320))

        pygame.display.update()
        clock.tick(30)

    pygame.quit()
