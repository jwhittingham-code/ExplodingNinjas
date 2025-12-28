from Setting import *
from Player import Player

pygame.init()

playergroup = pygame.sprite.Group()
player = Player(playergroup,True)
dummy = Player(playergroup)

running = True

while running:
    dt = clock.tick(frame_rate) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill("grey")
    testrects = [pygame.rect.FRect(0,win_h - 10, win_w, 10),pygame.rect.FRect(0, win_h -100, 100, 300),pygame.rect.FRect(win_w - 100, win_h -100, 100, 300),pygame.rect.FRect(150,win_h/2,50,10)]
    

    playercollide = []
   
    playergroup.update(dt)
    for i in testrects:
        pygame.draw.rect(screen, "green",i)
        playercollide.append(platformCollision(i,player))
    print(playercollide)
    playercollide = any(playercollide)
    if playercollide == False:
        player.grounded = False     
    pygame.display.flip()

pygame.quit()