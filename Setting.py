import pygame

win_w = 1280
win_h = 720
screen = pygame.display.set_mode((win_w,win_h))
clock = pygame.time.Clock()
frame_rate = 60

#Controller Mapping

right = pygame.K_RIGHT
left = pygame.K_LEFT
up = pygame.K_UP
down = pygame.K_DOWN
jump = pygame.K_SPACE
attack = pygame.K_x 


def platformCollision(platform, player):
    if player.rect.bottom > platform.top:
        if player.rect.left < platform.right and player.rect.right > platform.left:
            player.rect.bottom = platform.top
            player.grounded = True