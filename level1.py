import pygame

def pixel_collision(mask1, rect1, mask2, rect2):
    """
    Check if the non-transparent pixels of one mask contacts the non-transparent pixels of another.
    """
    offset_x = rect2[0] - rect1[0]
    offset_y = rect2[1] - rect1[1]
    # See if the two masks at the offset are overlapping.
    overlap = mask1.overlap(mask2, (offset_x, offset_y))
    return overlap != None

def level1():
    pygame.init()
    map = pygame.image.load("map1.png")
    map = map.subsurface((340, 340, 1365, 1365))
    map = pygame.transform.smoothscale(map, (800, 800))

    map_size = map.get_size()
    map_rect = map.get_rect()

    screen = pygame.display.set_mode(map_size)
    map = map.convert_alpha()

    for x in range(map.get_width()):
        for y in range(map.get_height()):
            r, g, b, a = map.get_at((x, y))
            if r > 240 and g > 240 and b > 240:
                map.set_at((x, y), (r, g, b, 0))

    map_mask = pygame.mask.from_surface(map)

    player = pygame.image.load("mouse.png").convert_alpha()
    player = pygame.transform.smoothscale(player, (25, 25))
    player_rect = player.get_rect()
    player_rect.center = (175, 610)
    player_mask = pygame.mask.from_surface(player)

    cheese_image = pygame.image.load("cheese.png").convert_alpha()
    cheese_image = pygame.transform.smoothscale(cheese_image, (25, 25))

    frame_count = 0


    clock = pygame.time.Clock()


    message_font = pygame.font.SysFont('monospace', 24)


    started = False


    is_alive = True

    pygame.mouse.set_visible(False)

    cheese_positions = [
        (100, 92),
        (250, 180),
        (606, 194),
        (202, 451),
        (656, 685)
    ]

    cheese_rects = []

    for position in cheese_positions:
        cheese_rect = cheese_image.get_rect(center=position)
        cheese_rects.append(cheese_rect)

    collected_cheese = 0
    counter_font = pygame.font.SysFont("monospace", 25)

    while is_alive:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                is_alive = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            player_rect.y -= 5
        if keys[pygame.K_s]:
            player_rect.y += 5
        if keys[pygame.K_a]:
            player_rect.x -= 5
        if keys[pygame.K_d]:
            player_rect.x += 5

        player_rect.clamp_ip(screen.get_rect())

        if pixel_collision(player_mask, player_rect, map_mask, map_rect):
            return False


        for cheese_rect in cheese_rects[:]:
            if player_rect.colliderect(cheese_rect):
                cheese_rects.remove(cheese_rect)
                collected_cheese += 1

        if len(cheese_rects) == 0:
            return True

        screen.fill((255, 255, 255))
        screen.blit(map, map_rect)

        for cheese_rect in cheese_rects:
            screen.blit(cheese_image, cheese_rect)

        screen.blit(player, player_rect)

        counter_text = counter_font.render(
            f"Cheese: {collected_cheese}/5",
            True,
            (255, 180, 0)
        )

        screen.blit(counter_text, (20, 15))

        frame_count += 1

        pygame.display.update()

        clock.tick(30)
