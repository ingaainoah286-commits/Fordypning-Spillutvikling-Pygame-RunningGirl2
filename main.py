import pygame
from pygame.locals import *

pygame.init()

# Screen setup
screen_width = 1080
screen_height = 750
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('RunningGirl')

clock = pygame.time.Clock()
fps = 60

# Game variables
ground_scroll = 0
scroll_speed = 6

# Load static images
bg_image = pygame.image.load('Background&Ground/BG.png')
ground_img = pygame.image.load('Background&Ground/RunningGirl_Ground1.png')



class Background(pygame.sprite.Sprite):
    """Background sprite - static, just for organization"""
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = bg_image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)


class Ground(pygame.sprite.Sprite):
    """Ground sprite - handles ground positioning"""
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = ground_img
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.frame_speed = 3



class Girl(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        
        self.x = 100
        self.y = 55  0
        
        # Load all animation frames with scaling
        self.animations = {
            'run': [pygame.transform.scale(pygame.image.load(f'Run/Run({i}).png').convert_alpha(), (125, 125)) for i in range(1, 21)],
            'jump': [pygame.transform.scale(pygame.image.load(f'Jump/Jump({i}).png').convert_alpha(), (125, 125)) for i in range(1, 31)],
            'idle': [pygame.transform.scale(pygame.image.load(f'Idle/Idle({i}).png').convert_alpha(), (125, 125)) for i in range(1, 17)],
            'walk': [pygame.transform.scale(pygame.image.load(f'Walk/Walk({i}).png').convert_alpha(), (125, 125)) for i in range(1, 21)],
            'dead': [pygame.transform.scale(pygame.image.load(f'Dead/Dead({i}).png').convert_alpha(), (125, 125)) for i in range(3, 31)]
        }
        
        # Animation state
        self.current_animation = 'run'
        self.frame_index = 0
        self.frame_counter = 0
        self.frame_speed = 3
        
        # Physics
        self.is_jumping = False
        self.velocity_y = 0
        self.gravity = 0.5
        self.ground_level = y
        
        # Set initial image
        self.image = self.animations[self.current_animation][0]
        self.rect = self.image.get_rect()
        self.rect.topleft = (self.x, self.y)
    
    def change_animation(self, new_animation):
        """Switch to a new animation"""
        if new_animation != self.current_animation and new_animation in self.animations:
            self.current_animation = new_animation
            self.frame_index = 0
            self.frame_counter = 0
    
    def handle_input(self, keys):
        """Handle keyboard input for state changes"""
        if keys[K_SPACE] and not self.is_jumping:
            self.is_jumping = True
            self.velocity_y = -15
            self.change_animation('jump')
        elif keys[K_LSHIFT]:
            self.change_animation('walk')
        elif not keys[K_SPACE] and not keys[K_LSHIFT] and not self.is_jumping:
            self.change_animation('run,walk')
    
    def update(self):
        """Update animation and physics"""
        # Handle jumping
        if self.is_jumping:
            self.velocity_y += self.gravity
            self.y += self.velocity_y
            
            if self.y >= self.ground_level:
                self.y = self.ground_level
                self.is_jumping = False
                self.velocity_y = 0
        
        # Update animation frame
        self.frame_counter += 1
        if self.frame_counter > self.frame_speed:
            self.frame_counter = 0
            self.frame_index += 1
            
            # Loop animation
            current_frames = self.animations[self.current_animation]
            if self.frame_index >= len(current_frames):
                self.frame_index = 0
            
            self.image = current_frames[self.frame_index]
        
        # Update rect position
        self.rect = self.image.get_rect()
        self.rect.topleft = (self.x, self.y)


# Create sprite groups
bg_group = pygame.sprite.Group()
ground_group = pygame.sprite.Group()
girl_group = pygame.sprite.Group()

# Create instances
background = Background(0, 0)
ground = Ground(0, 600)  # Position ground at bottom
girl = Girl(100, 500)

# Add to groups
bg_group.add(background)
ground_group.add(ground)
girl_group.add(girl)

# Main game loop
run = True
while run:
    clock.tick(fps)
    
    # Handle events
    for event in pygame.event.get():
        if event.type == QUIT:
            run = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                run = False
    
    # Get pressed keys
    keys = pygame.key.get_pressed()
    girl.handle_input(keys)
    
    # Update
    girl_group.update()
    
    # Draw (order matters: background first, then girl, then ground on top)
    screen.fill((0, 0, 0))  # Clear screen
    bg_group.draw(screen)
    girl_group.draw(screen)
    
    # Draw scrolling ground
    screen.blit(ground_img, (ground_scroll, 600))
    screen.blit(ground_img, (ground_scroll + ground_img.get_width(), 600))  # Seamless loop
    ground_scroll -= scroll_speed
    if ground_scroll <= -ground_img.get_width():
        ground_scroll = 0
    
    pygame.display.update()

pygame.quit()