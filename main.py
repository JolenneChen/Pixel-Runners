import pygame
import random
import sys

pygame.init()

width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Flying Object Animation")

clock = pygame.time.Clock()
class FlyingObject(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        # Load animation frames
        # Replace the name of the image
        self.frames = []
        for i in range(1,5):
            image = pygame.image.load(f"Bird{i}.png").convert_alpha()
            image = pygame.transform.scale(image,(80,60))
            self.frames.append(image)
        self.current_frame = 0
        self.image = self.frames[self.current_frame]
        self.rect = self.image.get_rect(center = (100,height//2))
        
        # movement speed
        self.speed_X = random.randint(3,6)
        self.speed_Y = random.choice([-2,-1,0,1,2])
        
    def animation_state(self):
        # cycle through frames
        self.current_frame += 1
        if self.current_frame >= len(self.frames):
            self.current_frame = 0 
        self.image = self.frames[self.current_frame]
            
    def update(self):
        # animate
        self.animation_state()
        # random horizontal movement
        self.rect.x += self.speed_X
        self.rect.y += self.speed_Y
            
        # bounce vertically
        if self.rect.top <= 0 or self.rect.bottom >= height:
            self.speed_Y *= -1
                
                
            # reset position if off screen
        if self.rect.left > width:
            self.rect.right = 0 
            self.rect.y = random.randint(50,height-50)
            self.speed_X = random.randint(3,6)
            self.speed_Y = random.choice([-2,-1,0,1,2])
                

                
            
        
# sprite group
flying_object = FlyingObject()
all_sprites = pygame.sprite.Group(flying_object)

# main loop
running = True
while running :
    for event in pygame.event.get():
        if event.type ==  pygame.QUIT:
            running = False

    # clear screen
    screen.fill((135,206,235))
    
    # update and draw sprites
    all_sprites.update()
    all_sprites.draw(screen)
    
    # refresh display
    pygame.display.flip()
    clock.tick(10)
    
    
pygame.quit()
sys.exit()

        
        
        
            

  