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
    screen.fill("black")
    testrect = pygame.rect.FRect(0,win_h - 100, win_w, 50)
    pygame.draw.rect(screen, "green",testrect)


   
    playergroup.update(dt)
    platformCollision(testrect,player)
    pygame.display.flip()

pygame.quit()