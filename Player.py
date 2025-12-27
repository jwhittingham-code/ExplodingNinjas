from Setting import *

class Player(pygame.sprite.Sprite):
    def __init__(self,Groups):
        super().__init__(Groups)
        self.width =6
        self.height = 12
        self.collisionrect = pygame.rect.FRect(50, win_h/4, self.width, self.height)
        # self.image = pygame.image.load("Art/Ninja/tinyninja1.png").convert_alpha()
        self.previousdirection = 1
        # self.rect = self.image.get_frect()

        self.timer = 0
        self.currenttime = 0
        
        self.direction = pygame.math.Vector2(1,1)
        self.jumpspeed = 0
        self.jumping = False
        self.grounded = False
        self.speed = 0
        self.accel = 20
        self.maxSpeed = 100

        self.idleAnim = []
        for i in range(1,7):
            self.idleAnim.append(pygame.image.load(f"Art/Ninja/tinyninja{i}.png").convert_alpha())
        
        self.runAnim = []
        for i in range(8,10):
            self.runAnim.append(pygame.image.load(f"Art/Ninja/tinyninja{i}.png").convert_alpha())
        
        self.jumpAnim = []
        for i in range(12,13):
            self.jumpAnim.append(pygame.image.load(f"Art/Ninja/tinyninja{i}.png").convert_alpha())

        self.fallAnim = []
        for i in range(14,16):
            self.fallAnim.append(pygame.image.load(f"Art/Ninja/tinyninja{i}.png").convert_alpha())

        print("runanim range: ", len(self.runAnim))
        print("idleanim range: ", len(self.idleAnim))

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

    def update(self, dt):
        self.currenttime = pygame.time.get_ticks()
        if self.animtimer < self.currenttime:
            self.animtimer = self.currenttime + (frame_rate *2)
            self.currentframe += 1
            if self.currentframe >= len(self.currentAnim):
                self.currentframe = 0
            self.image = self.currentAnim[self.currentframe]
            if self.direction.x == -1:
                self.image = pygame.transform.flip(self.image, True, False)
        
        

        # if self.previousdirection != self.direction.x:
        #     for i in self.currentAnim:
        #         self.currentAnim[i] = pygame.transform.flip(self.currentAnim[i],True,False)
        # self.previousdirection = self.direction.x
        
        self.getInput()
        self.movement(dt)
        self.rect.centerx,self.rect.bottom = self.collisionrect.centerx, self.collisionrect.bottom - 1
        
        pygame.draw.rect(screen,"red",self.collisionrect,width= 1)
        
        
        screen.blit(self.image, self.rect)