
import pygame


def level2():
    pygame.init()

    screen = pygame.display.set_mode((353, 195))
    clock = pygame.time.Clock()

    font = pygame.font.Font(None, 36)

    background = pygame.image.load("level2.jpeg")

    cat = pygame.image.load("tom.png")
    cat = pygame.transform.smoothscale(cat, (80, 80))

    mouse = pygame.image.load("mouse.png")
    mouse = pygame.transform.smoothscale(mouse, (50, 50))

    cat_x = -100
    cat_y = 145

    mouse_x = 250
    mouse_y = 20

    fall_speed = 0
    gravity = 0.18

    timer = 0

    is_alive = True

    while is_alive:

        dt = clock.tick(60) / 1000

        # Check for events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

        # Get keyboard input
        keys = pygame.key.get_pressed()

        # Jump when the mouse is on the ground
        if keys[pygame.K_UP] and mouse_y >= 145:
            fall_speed = -4.5

        # Fall faster when down is pressed
        if keys[pygame.K_DOWN]:
            fall_speed += 0.3

        # Move left and right
        if keys[pygame.K_LEFT]:
            mouse_x -= 3

        if keys[pygame.K_RIGHT]:
            mouse_x += 3

        # Keep mouse on screen
        if mouse_x < 0:
            mouse_x = 0

        if mouse_x > 303:
            mouse_x = 303

        # Move the cat
        cat_x += 2 + timer * 0.75

        if cat_x > 353:
            cat_x = -100

        # Apply gravity
        fall_speed += gravity
        mouse_y += fall_speed

        if mouse_y > 145:
            mouse_y = 145
            fall_speed = 0

        # Update timer
        timer += dt

        # Create collision rectangles
        mouse_rect = pygame.Rect(mouse_x + 10, mouse_y + 10, 30, 30)
        cat_rect = pygame.Rect(cat_x + 20, cat_y + 20, 40, 40)

        # Check if the cat catches the mouse
        if mouse_rect.colliderect(cat_rect):
            return False

        # Check if the mouse survives for 10 seconds
        if timer > 10:
            return True

        # Draw background and characters
        screen.blit(background, (0, 0))
        screen.blit(cat, (cat_x, cat_y))
        screen.blit(mouse, (mouse_x, mouse_y))

        # Display timer
        timer_text = font.render(str(round(timer)), True, (255, 255, 255))
        screen.blit(timer_text, (10, 10))

        pygame.display.update()
