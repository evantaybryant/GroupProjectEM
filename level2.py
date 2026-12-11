import pygame

pygame.init()
screen = pygame.display.set_mode((353, 195))
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 54)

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
game_over = False
message = ""

running = True
while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:
        # read the keyboard every frame
        keys = pygame.key.get_pressed()

        # jump if Space is held and the mouse is on the ground
        # read the keyboard every frame
        keys = pygame.key.get_pressed()

        # up arrow: jump when the mouse is on the ground
        if keys[pygame.K_UP] and mouse_y >= 144:
            fall_speed = -4.5

        # down arrow: pull the mouse down faster
        if keys[pygame.K_DOWN]:
            fall_speed = fall_speed + 0.3

        # left and right arrows: move sideways
        if keys[pygame.K_LEFT]:
            mouse_x = mouse_x - 3
        if keys[pygame.K_RIGHT]:
            mouse_x = mouse_x + 3

        # keep the mouse on the screen
        if mouse_x < 0:
            mouse_x = 0
        if mouse_x > 303:
            mouse_x = 303

        # move the cat
        cat_x = cat_x + 2 + timer * 0.75
        if cat_x > 353:
            cat_x = -100

        # gravity
        fall_speed = fall_speed + gravity
        mouse_y = mouse_y + fall_speed
        if mouse_y > 145:
            mouse_y = 145
            fall_speed = 0

        # count time
        timer = timer + dt

        # check if the mouse hit the cat, or if time is up
        mouse_rect = pygame.Rect(mouse_x + 10, mouse_y + 10, 30, 30)
        cat_rect = pygame.Rect(cat_x + 20, cat_y + 20, 40, 40)
        if mouse_rect.colliderect(cat_rect):
            game_over = True
            message = "YOU LOSE!"
        elif timer > 10:
            game_over = True
            message = "YOU WIN!"

    # draw everything
    screen.blit(background, (0, 0))
    screen.blit(cat, (cat_x, cat_y))
    screen.blit(mouse, (mouse_x, mouse_y))

    if game_over:
        text = big_font.render(message, True, (255, 255, 255))
        screen.blit(text, (90, 80))
    else:
        timer_text = font.render(str(round(timer)), True, (255, 255, 255))
        screen.blit(timer_text, (10, 10))

    pygame.display.flip()

pygame.quit()