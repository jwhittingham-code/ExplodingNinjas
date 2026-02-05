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
        
        self.attackrect = pygame.rect.FRect(self.collisionrect.left,self.collisionrect.top,self.width *2, self.height)
        self.attacking = False
        self.attackfx = self.importanim(1,4,"Art/Attack","attack","png")
        self.fxframe = 0
        self.attackimg = self.attackfx[self.fxframe]

        self.attacktimer = 0
        self.jumptimer = 0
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

        self.playercollide = []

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
            self.jumptimer = self.currenttime + 400
            self.currentAnim =self.jumpAnim
        if self.jumping:
            if self.jumptimer < self.currenttime:
                self.direction.y = 1
                self.jumping = False
                self.jumpspeed = 0
                self.currentAnim = self.fallAnim
            self.jumpspeed -= self.accel

            
        if self.jumping == False and self.grounded == False:
            self.jumpspeed += self.accel
            self.currentAnim = self.fallAnim 

        if keys[attack] and self.attacking == False:
            self.attacking = True
            self.attacktimer = self.currenttime + 180
        
        if self.attacktimer < self.currenttime:
            self.attacking = False
        
                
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
        
        
        if self.direction.x == 1:
            self.attackrect.bottomleft = self.collisionrect.bottomright
        elif self.direction.x == -1:
            self.attackrect.bottomright = self.collisionrect.bottomleft

    def animation(self):
        if self.animtimer < self.currenttime:
            self.animtimer = self.currenttime + (frame_rate *2)
            self.currentframe += 1
            if self.currentframe >= len(self.currentAnim):
                self.currentframe = 0
            self.image = self.currentAnim[self.currentframe]
            if self.direction.x == -1:
                self.image = pygame.transform.flip(self.image, True, False)
                self.attackimg = pygame.transform.flip(self.attackimg,True,False)
        
        

    def platformCollision(self,platform):
        iscollide = self.collisionrect.colliderect(platform)
        if self.collisionrect.bottom > platform.top and self.collisionrect.top < platform.top:
                if self.collisionrect.left < platform.right and self.collisionrect.right > platform.left:
                    self.collisionrect.bottom = platform.top+1
                    self.grounded = True
                
            
        elif self.collisionrect.top < platform.bottom and self.collisionrect.bottom > platform.bottom:
            if self.collisionrect.left < platform.right and self.collisionrect.right > platform.left:
                    self.collisionrect.top = platform.bottom
                    self.timer = self.currenttime
                    #this basically cancels the jump by killing the timer used in with jump in the input function.
        
        elif self.collisionrect.top > platform.top and self.collisionrect.bottom < platform.bottom:
            if self.collisionrect.left < platform.right and self.collisionrect.right > platform.right:
                self.collisionrect.left = platform.right
                if self.isplayer == False:
                    self.direction.x = 1
            elif self.collisionrect.right > platform.left and self.collisionrect.left < platform.left:
                self.collisionrect.right = platform.left
                if self.isplayer == False:
                    self.direction.x = -1
        return iscollide
    
    def screencollision(self):
        if self.collisionrect.x <= 0:
            self.collisionrect.x = 0
            if self.isplayer == False:
                self.direction.x = 1
        elif self.collisionrect.x + self.width >= win_w:
            self.collisionrect.x = win_w - self.width
            if self.isplayer == False:
                self.direction.x = -1
        
        if self.collisionrect.y <= 0:
            self.collisionrect.y = 0
        elif self.collisionrect.y + self.height >= win_h:
            self.collisionrect.y = win_h - self.height
            

    def update(self, dt):
        self.currenttime = pygame.time.get_ticks()
        
        
        self.animation()
        if self.isplayer:
            self.getInput()
        elif self.isplayer == False:
            if self.grounded == False:
                self.jumpspeed += self.accel
            self.speed += self.accel
        
        self.screencollision()
        self.movement(dt)
       
        self.playercollide=[]
        for i in testrects:
            self.playercollide.append(self.platformCollision(i))
        isTouchingGround = any(self.playercollide)
        
        if isTouchingGround == False:
            self.grounded = False  
        
        pygame.draw.rect(screen,"red",self.collisionrect,width= 1)
        if self.attacking:
            pygame.draw.rect(screen,"red",self.attackrect)
            #screen.blit(self.attackimg,self.attackrect)
        
        screen.blit(self.image, self.rect)
        