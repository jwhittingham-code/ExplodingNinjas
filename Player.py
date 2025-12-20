from Setting import *

class Player(pygame.sprite.Sprite):
    def __init__(self,Groups):
        super().__init__(Groups)
        self.width = 20
        self.height = 40
        self.rect = pygame.rect.FRect(win_w/2, win_h/2, self.width, self.height)
        
        self.timer = 0
        self.currenttime = 0
        
        self.direction = pygame.math.Vector2(0,1)
        self.jumpspeed = 0
        self.jumping = False
        self.grounded = False
        self.speed = 0
        self.accel = 40
        self.maxSpeed = 500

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
            self.timer = self.currenttime + 400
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

        self.rect.centerx += (self.speed * dt) * self.direction.x
        if self.jumping or self.grounded ==False and self.jumping == False:
            self.rect.centery += (self.jumpspeed * dt) * self.direction.y

    def update(self, dt):
        self.currenttime = pygame.time.get_ticks()
        print(self.timer)
        self.getInput()
        self.movement(dt)
        pygame.draw.rect(screen,"white",self.rect)