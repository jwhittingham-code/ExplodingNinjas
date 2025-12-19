from Setting import *
from Player import Player

pygame.init()

playergroup = pygame.sprite.Group()
player = Player(playergroup)

running = True

while running:
    dt = clock.tick(frame_rate) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
            
   # print(dt)
    screen.fill("black")
    playergroup.update(dt)
    pygame.display.flip()

pygame.quit()