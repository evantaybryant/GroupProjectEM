import random
import time
import pygame

pygame.init()
screen = pygame.display.set_mode((640, 200))
pygame.display.set_caption("Level 3: Red Light, Green Light")
clock = pygame.time.Clock()
mouse_img = pygame.transform.scale(pygame.image.load("mouse.png").convert(), (40, 40))
mouse_img.set_colorkey((255, 255, 255))
cat_img = pygame.transform.scale(pygame.image.load("level3tom.png").convert(), (80, 80))
cat_img.set_colorkey((255, 255, 255))
font = pygame.font.SysFont(None, 36)

finish_x = 580
time_limit = 40
speed = 3
setback = 60

def light_time(color):
    return random.uniform(2, 4) if color == "green" else random.uniform(1.5, 3)

x = 20
color = "green"
change_at = time.time() + light_time(color)
end_at = time.time() + time_limit
was_pressing = False
message = ""
won = False
running = True

while running:
    now = time.time()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    while now >= change_at:
        color = "red" if color == "green" else "green"
        change_at += light_time(color)
        message = ""

    pressing = pygame.key.get_pressed()[pygame.K_RIGHT]
    if pressing and color == "green":
        x += speed
    elif pressing and not was_pressing:
        x = max(20, x - setback)
        message = "Caught on red!"
    was_pressing = pressing

    if x >= finish_x:
        won = True
        running = False
    if now >= end_at:
        running = False

    screen.fill((30, 30, 30))
    light_colors = (0, 255, 0) if color == "green" else (255, 0, 0)
    pygame.draw.circle(screen, light_colors, (320, 40), 25)
    screen.blit(mouse_img, (x, 100))
    screen.blit(cat_img, (finish_x + 10, 80))
    pygame.draw.line(screen, (255, 255, 255), (finish_x, 60), (finish_x, 180), 4)
    left = max(0, int(end_at - now))
    screen.blit(font.render(f"Time: {left}  {message}", True, (255, 255, 255)), (20, 160))
    pygame.display.flip()
    clock.tick(60)

screen.fill((30, 30, 30))
result = "You made it! Level 3 complete." if won else "Time is up!"
screen.blit(font.render(result, True, (255, 255, 255)), (120, 90))
pygame.display.flip()
pygame.time.wait(2000)
pygame.quit()