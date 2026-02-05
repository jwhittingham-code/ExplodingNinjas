from Setting import *
from Player import Player
from Menu import *

pygame.init()
gamestate = GameState.Play
playergroup = pygame.sprite.Group()
player = Player(playergroup,True)
dummy = [Player(playergroup),Player(playergroup)]
dummy[1].collisionrect.x = 700

menufont = pygame.font.Font(None, 30)
selectsound = pygame.mixer.Sound("Sound/MenuConfirm.wav")
confirmsound = pygame.mixer.Sound("Sound/MenuSelect.wav")


running = True

while running:
    dt = clock.tick(frame_rate) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    if gamestate == GameState.MainMenu:
        gamestate = menu(menufont,menufont,selectsound,confirmsound)
    elif gamestate == GameState.Play:
        screen.fill("grey")
        
        playergroup.update(dt)
        for i in testrects:
           pygame.draw.rect(screen, "green",i)
     

        for i in dummy:
            if player.attacking == True:
                if i.collisionrect.colliderect(player.attackrect):
                    i.kill()

    pygame.display.flip()

pygame.quit()