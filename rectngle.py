import pygame

screen = pygame.display.set_mode((400,300))
done = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    pygame.draw.rect(screen,(0,125,225),pygame.Rect(30,30,80,60))

    pygame.display.flip()
