import pygame

win_w = 640
win_h = 480
screen = pygame.display.set_mode((win_w,win_h),pygame.SCALED)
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
    if player.collisionrect.bottom > platform.top:
        if player.collisionrect.left < platform.right and player.collisionrect.right > platform.left:
            player.collisionrect.bottom = platform.top
            player.grounded = True