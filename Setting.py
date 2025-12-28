import pygame
from enum import Enum
class GameState(Enum):
     MainMenu = 0
     Play = 1
     Options = 3
     GameOver = 4

win_w = 480
win_h = 240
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
    iscollide = player.collisionrect.colliderect(platform)
    if player.collisionrect.bottom > platform.top and player.collisionrect.top < platform.top:
            if player.collisionrect.left < platform.right and player.collisionrect.right > platform.left:
                player.collisionrect.bottom = platform.top+1
                player.grounded = True
           
    elif player.collisionrect.top < platform.bottom and player.collisionrect.bottom > platform.bottom:
         if player.collisionrect.left < platform.right and player.collisionrect.right > platform.left:
                player.collisionrect.top = platform.bottom
                player.timer = player.currenttime
                #this basically cancels the jump by killing the timer used in with jump in the input function.
    
    elif player.collisionrect.top > platform.top and player.collisionrect.bottom < platform.bottom:
         if player.collisionrect.left < platform.right and player.collisionrect.right > platform.right:
              player.collisionrect.left = platform.right
         elif player.collisionrect.right > platform.left and player.collisionrect.left < platform.left:
              player.collisionrect.right = platform.left
    return iscollide
    