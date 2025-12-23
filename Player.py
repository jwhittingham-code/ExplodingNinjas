from Setting import *

class Player(pygame.sprite.Sprite):
    def __init__(self,Groups):
        super().__init__(Groups)
        self.width =6
        self.height = 12
        self.collisionrect = pygame.rect.FRect(win_w/2, win_h/2, self.width, self.height)
        self.image = pygame.image.load("Art/Ninja/tinyninja1.png").convert_alpha()
        self.previousdirection = 1
        self.rect = self.image.get_frect()

        self.timer = 0
        self.currenttime = 0
        
        self.direction = pygame.math.Vector2(1,1)
        self.jumpspeed = 0
        self.jumping = False
        self.grounded = False
        self.speed = 0
        self.accel = 20
        self.maxSpeed = 250

    def getInput(self):
        keys = pygame.key.get_pressed()
        
        if (not keys[right] and not keys[left])or ( keys[right] and  keys[left]) :
            self.speed -= self.accel
        elif keys[right]:
            self.direction.x = 1
            self.speed += self.accel
        elif keys[left]:
            self.direction.x = -1
            self.speed += self.accel
        
        if keys[jump] and self.jumping == False and self.grounded:
            self.direction.y = -1
            self.jumpspeed = self.maxSpeed*2
            self.jumping = True
            self.grounded = False
            self.timer = self.currenttime + 200
        if self.jumping:
            if self.timer < self.currenttime:
                self.direction.y = 1
                self.jumping = False
                self.jumpspeed = 0
            self.jumpspeed -= self.accel
            #5 here feels like a "magic number" if I end up adjusting accel it will affect both movement and jump
            #is this worth its own variable? same goes for MaxSpeeds use.
        if self.jumping == False and self.grounded == False:
            self.jumpspeed += self.accel
        
                
    def movement(self,dt):
        if self.speed > self.maxSpeed:
            self.speed = self.maxSpeed
        if self.speed < 0:
            self.speed = 0
        
        
        if self.jumpspeed > self.maxSpeed*2:
            self.jumpspeed = self.maxSpeed *2
        if self.jumpspeed < 0:
            self.jumpspeed = 0

        self.collisionrect.centerx += (self.speed * dt) * self.direction.x
        if self.jumping or self.grounded ==False and self.jumping == False:
            self.collisionrect.centery += (self.jumpspeed * dt) * self.direction.y

    def update(self, dt):
        self.currenttime = pygame.time.get_ticks()
        if self.previousdirection != self.direction.x:
            self.image = pygame.transform.flip(self.image,True,False)
        self.previousdirection = self.direction.x
        print(self.timer)
        self.getInput()
        self.movement(dt)
        self.rect.centerx,self.rect.bottom = self.collisionrect.centerx, self.collisionrect.bottom
        pygame.draw.rect(screen,"red",self.collisionrect,width= 1)
        self.image
        screen.blit(self.image, self.rect)