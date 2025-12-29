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

