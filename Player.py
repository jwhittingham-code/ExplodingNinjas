from Setting import *

class Player(pygame.sprite.Sprite):
    def __init__(self,Groups):
        super().__init__(Groups)
        self.width = 20
        self.height = 40
        self.rect = pygame.rect.FRect(win_w/2, win_h/2, self.width, self.height)
        self.direction = 0
        self.speed = 0
        self.accel = 40
        self.maxSpeed = 500

    def getInput(self):
        keys = pygame.key.get_pressed()
        if keys[right]:
            self.direction = 1
            self.speed += self.accel
        
        if keys[left]:
            self.direction = -1
            self.speed += self.accel
        
        if not keys[right] and not keys[left]:
            self.speed -= self.accel

                
    def movement(self,dt):
        if self.speed > self.maxSpeed:
            self.speed = self.maxSpeed
        if self.speed < 0:
            self.speed = 0
        self.rect.centerx += self.speed * self.direction * dt
        print(self.speed)

    def update(self, dt):
        self.getInput()
        self.movement(dt)
        pygame.draw.rect(screen,"white",self.rect)