from Setting import *

class Player(pygame.sprite.Sprite):
    def importanim(self,start,end,path,filename,filetype):
        animlist = []
        for i in range(start,end):
            animlist.append(pygame.image.load(f"{path}/{filename}{i}.{filetype}").convert_alpha())
        return animlist

    def __init__(self,Groups,isplayer = False):
        super().__init__(Groups)
        self.isplayer = isplayer
        self.width =6
        self.height = 12
        self.collisionrect = pygame.rect.FRect(50, win_h/4, self.width, self.height)

        self.timer = 0
        self.currenttime = 0
        
        self.direction = pygame.math.Vector2(1,1)
        self.jumpspeed = 0
        self.jumping = False
        self.grounded = False
        self.speed = 0
        self.accel = 20
        self.maxSpeed = 100

        self.idleAnim = self.importanim(1,7,"Art/Ninja","tinyninja","png")
                
        self.runAnim = self.importanim(8,10,"Art/Ninja","tinyninja","png")
        
        self.jumpAnim = self.importanim(12,13,"Art/Ninja","tinyninja","png")

        self.fallAnim = self.importanim(14,16,"Art/Ninja","tinyninja","png") 

        self.currentAnim = self.runAnim
        self.currentframe = 0
        self.animtimer = 0
        self.image = self.currentAnim[self.currentframe]
        self.rect = self.image.get_frect()

    def getInput(self):
        keys = pygame.key.get_pressed()
        
        if (not keys[right] and not keys[left])or ( keys[right] and  keys[left]) :
            self.speed -= self.accel
            if self.grounded:
                self.currentAnim = self.idleAnim
        elif keys[right]:
            self.direction.x = 1
            self.speed += self.accel
            if self.grounded:
                self.currentAnim = self.runAnim
        elif keys[left]:
            self.direction.x = -1
            self.speed += self.accel
            if self.grounded:
                self.currentAnim = self.runAnim
        
        if keys[jump] and self.jumping == False and self.grounded:
            self.direction.y = -1
            self.jumpspeed = self.maxSpeed*5
            self.jumping = True
            self.grounded = False
            self.timer = self.currenttime + 400
            self.currentAnim =self.jumpAnim
        if self.jumping:
            if self.timer < self.currenttime:
                self.direction.y = 1
                self.jumping = False
                self.jumpspeed = 0
                self.currentAnim = self.fallAnim
            self.jumpspeed -= self.accel

            #5 here feels like a "magic number" if I end up adjusting accel it will affect both movement and jump
            #is this worth its own variable? same goes for MaxSpeeds use.
        if self.jumping == False and self.grounded == False:
            self.jumpspeed += self.accel
            self.currentAnim = self.fallAnim
        
                
    def movement(self,dt):
        if self.speed > self.maxSpeed:
            self.speed = self.maxSpeed
        if self.speed < 0:
            self.speed = 0
        
        
        if self.jumpspeed > self.maxSpeed*5:
            self.jumpspeed = self.maxSpeed *5
        if self.jumpspeed < 0:
            self.jumpspeed = 0

        self.collisionrect.centerx += (self.speed * dt) * self.direction.x
        if self.jumping or self.grounded ==False and self.jumping == False:
            self.collisionrect.centery += (self.jumpspeed * dt) * self.direction.y
        
        self.rect.centerx,self.rect.bottom = self.collisionrect.centerx, self.collisionrect.bottom - 1

    def animation(self):
        if self.animtimer < self.currenttime:
            self.animtimer = self.currenttime + (frame_rate *2)
            self.currentframe += 1
            if self.currentframe >= len(self.currentAnim):
                self.currentframe = 0
            self.image = self.currentAnim[self.currentframe]
            if self.direction.x == -1:
                self.image = pygame.transform.flip(self.image, True, False)

    def update(self, dt):
        self.currenttime = pygame.time.get_ticks()
        
        
        self.animation()
        if self.isplayer:
            self.getInput()
        self.movement(dt)
        
        # pygame.draw.rect(screen,"red",self.collisionrect,width= 1)
        
        screen.blit(self.image, self.rect)