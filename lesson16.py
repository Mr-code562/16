import pygame 
import sys 
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Collision: Player vs Target - Win on collision.")
clock = pygame.time.Clock()
FONT = pygame.font.SysFont("Arial", 48)
SMALL_FONT = pygame.font.SysFont("Arial", 24)
WHITE = (255,255,255)
BLACK = (0,0,0)
PLAYER_COLOR = (30, 144, 255)
TARGET_COLOR = (34, 139, 34)
WIN_BG = (240, 240, 200)
background = pygame.image.load("Redbutton.gif").convert()
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

class Player(pygame.sprite.Sprite):
    def __init__(self, pos=(100,100), size=(60,60), speed=6):
        super().__init__()
        self.image = pygame.Surface(size)
        self.image.fill(PLAYER_COLOR)
        self.rect = self.image.get_rect(center=pos)
        self.speed=speed
    def update(self,keys):
        dx = dy = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx = -self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx = self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            dy = -self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            dy = self.speed
        self.rect.x += dx
        self.rect.y += dy
        self.rect.clamp_ip(screen.get_rect())

class Target(pygame.sprite.Sprite):
    def __init__(self, pos=(600,400), size=(80,80)):
        super().__init__()
        self.image=pygame.Surface(size)
        self.image.fill(TARGET_COLOR)
        self.rect = self.image.get_rect(center=pos)

player= Player(pos=(100,100))
target= Target(pos=(600,300))
all_sprites =pygame.sprite.Group(player, target)
player_group = pygame.sprite.Group(player)
target_group = pygame.sprite.Group(target)

won=False
win_timer = 0
WIN_DISPLAY_MS= 3000

def check_collision_rect():
    """Rect-based collision check."""
    return player.rect.colliderect(target.rect)

def draw_win_message():
    overlay = pygame.surface((WIDTH,HEIGHT))
    overlay.fill(WIN_BG)
    overlay.set_alpha(220)
    screen.blit(overlay, (0,0))
    text = FONT.render("YOU WIN!", True, BLACK)
    sub = SMALL_FONT.render("Press ESC to quit", True, BLACK)
    screen.blit(text,text.get_rect(center=(WIDTH//2, HEIGHT//2 - 20)))
    screen.blit(sub,sub.get_rect(center=(WIDTH//2, HEIGHT//2 + 40)))

while True:
    dt = clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    if not won:
        keys = pygame.key.get_pressed()
        player.update(keys)
        collided = check_collision_rect()
        if collided:
            won=True
            win_timer = pygame.time.get_ticks()

    screen.blit(background, (0,0))
    all_sprites.draw(screen)

    if won:
        draw_win_message()
        if pygame.time.get_ticks() - win_timer >= WIN_DISPLAY_MS:
            pass
pygame.display.flip()
