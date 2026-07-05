import pygame
pygame.init()
screen = pygame.display.set_mode((600, 400))
screen.fill((35,46,243))
pygame.display.set_caption("My First Game🎮")

pygame.draw.rect(screen,(255, 0, 0), (200), 150, 84, 64))
pygame.display.update()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()