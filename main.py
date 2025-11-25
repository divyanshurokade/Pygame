import pygame
import os
pygame.font.init()
pygame.init()

WIDTH, HEIGHT = 900, 500
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Star Wars")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
BORDER = pygame.Rect(WIDTH//2-5, 0, 10, HEIGHT)
FPS = 60
VELOCITY = 5
BULLET_VELOCITY = 7
HEALTH_FONT = pygame.font.SysFont("conicsans", 40)
MAX_BULLET = 3
SPACESHIP_WIDTH, SPACESHIP_HEIGHT = 55, 40

STARWARS_RECT1_HIT = pygame.USEREVENT + 1
STARWARS_RECT2_HIT = pygame.USEREVENT + 2
image_path = os.path.join('Assets', 'Assets', 'starwars_spaceship.png')
STARWARS_SPACESHIP_IMAGE = pygame.image.load(image_path) if os.path.exists(image_path) else None

STARWARS_SPACESHIP = pygame.transform.rotate(pygame.transform.scale(STARWARS_SPACESHIP_IMAGE, (SPACESHIP_WIDTH, SPACESHIP_HEIGHT)), 90)
STARWARS_SPACESHIP_ROTATED = pygame.transform.rotate(pygame.transform.scale(STARWARS_SPACESHIP_IMAGE, (SPACESHIP_WIDTH, SPACESHIP_HEIGHT)), 90)

SPACE = pygame.transform.scale(pygame.image.load(os.path.join('Assets', 'Assets', 'space.png')), (WIDTH, HEIGHT))

starwars_rect1 = pygame.Rect(100, 300, SPACESHIP_WIDTH, SPACESHIP_HEIGHT)
starwars_rect2 = pygame.Rect(700, 300, SPACESHIP_WIDTH, SPACESHIP_HEIGHT)

starwars_rect1_bullets = []
starwars_rect2_bullets = []

starwars_rect1_health = 10
starwars_rect2_health = 10

def draw_window(starwars_rect1, starwars_rect2, starwars_rect1_bullets, starwars_rect2_bullets, starwars_rect1_health,starwars_rect2_health ):
    
    WINDOW.blit(SPACE, (0,0))    
    pygame.draw.rect(WINDOW, BLACK, BORDER)
    starwars_rect1_health_text = HEALTH_FONT.render("Health:" + str(starwars_rect1_health), 1, WHITE)
    starwars_rect2_health_text = HEALTH_FONT.render("Health:" + str(starwars_rect2_health), 1, WHITE)
    WINDOW.blit(starwars_rect2_health_text, (WIDTH - starwars_rect1_health_text.get_width() - 10, 10))
    WINDOW.blit(starwars_rect1_health_text, (10, 10))
    WINDOW.blit(STARWARS_SPACESHIP, (starwars_rect1.x, starwars_rect1.y))
    WINDOW.blit(STARWARS_SPACESHIP_ROTATED, (starwars_rect2.x, starwars_rect2.y))
    
    for bullet in starwars_rect1_bullets:
            pygame.draw.rect(WINDOW, RED, bullet)
    for bullet in starwars_rect2_bullets:
            pygame.draw.rect(WINDOW, YELLOW, bullet)         
    pygame.display.update()
    
    
    
def handle_bullets(starwars_rect1_bullets, starwars_rect2_bullets, starwars_rect1, starwars_rect2):
        for bullet in starwars_rect1_bullets[:]:
                bullet.x += BULLET_VELOCITY
                if bullet.x > WIDTH:
                        starwars_rect1_bullets.remove(bullet)
                elif starwars_rect2.colliderect(bullet):
                        pygame.event.post(pygame.event.Event(STARWARS_RECT2_HIT))
                        starwars_rect1_bullets.remove(bullet)
                        
        for bullet in starwars_rect2_bullets[:]:
                bullet.x -= BULLET_VELOCITY
                if bullet.x < 0:
                        starwars_rect2_bullets.remove(bullet)
                elif starwars_rect1.colliderect(bullet):
                        pygame.event.post(pygame.event.Event(STARWARS_RECT1_HIT))
                        starwars_rect2_bullets.remove(bullet)

def starwars_rect1_movement(keys_pressed, starwars_rect1):
        if keys_pressed[pygame.K_a] and starwars_rect1.x - VELOCITY > 0: #left
                starwars_rect1.x -= VELOCITY
        if keys_pressed[pygame.K_d] and starwars_rect1.x + starwars_rect1.width < BORDER.x: #right
                starwars_rect1.x += VELOCITY
        if keys_pressed[pygame.K_w] and starwars_rect1.y - VELOCITY > 0: #up
                starwars_rect1.y -= VELOCITY
        if keys_pressed[pygame.K_s] and starwars_rect1.y + VELOCITY + starwars_rect1.height < HEIGHT: #down
                starwars_rect1.y += VELOCITY
                
def starwars_rect2_movement(keys_pressed, starwars_rect2):
        if keys_pressed[pygame.K_LEFT] and starwars_rect2.x - VELOCITY > BORDER.x + BORDER.width: #left
                starwars_rect2.x -= VELOCITY
        if keys_pressed[pygame.K_RIGHT] and starwars_rect2.x + starwars_rect2.width < WIDTH: #right
                starwars_rect2.x += VELOCITY
        if keys_pressed[pygame.K_UP] and starwars_rect2.y - VELOCITY > 0: #up
                starwars_rect2.y -= VELOCITY
        if keys_pressed[pygame.K_DOWN] and  starwars_rect2.y + VELOCITY + starwars_rect2.height < HEIGHT: #down
                starwars_rect2.y += VELOCITY
                
def main():
    global starwars_rect1_health, starwars_rect2_health
    clock = pygame.time.Clock()
    run = True
    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                        run = False
        
                if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_LCTRL and len(starwars_rect1_bullets) < MAX_BULLET:
                                bullet = pygame.Rect(starwars_rect1.x + starwars_rect1.width, starwars_rect1.y + starwars_rect1.height//2 -2, 10, 5)
                                starwars_rect1_bullets.append(bullet)
                        if event.key == pygame.K_RCTRL and len(starwars_rect2_bullets) < MAX_BULLET:
                                bullet = pygame.Rect(starwars_rect2.x, starwars_rect2.y + starwars_rect2.height//2 -2, 10, 5)
                                starwars_rect2_bullets.append(bullet)
                                
                if event.type == STARWARS_RECT1_HIT:
                        starwars_rect1_health -=1
                if event.type == STARWARS_RECT2_HIT:
                        starwars_rect2_health -= 1
                
                winner_text = ""        
                if starwars_rect1_health <= 0:
                        winner_text = "Yellow Wins!"
                if starwars_rect2_health <=0:
                        winner_text = "Red Wins!"
                if winner_text != "":
                        pass
                
        keys_pressed = pygame.key.get_pressed()
        starwars_rect1_movement(keys_pressed, starwars_rect1)
        starwars_rect2_movement(keys_pressed, starwars_rect2)
        handle_bullets(starwars_rect1_bullets, starwars_rect2_bullets, starwars_rect1, starwars_rect2)
        
        draw_window(starwars_rect1, starwars_rect2, starwars_rect1_bullets, starwars_rect2_bullets, starwars_rect1_health, starwars_rect2_health)
        
        pygame.display.update()
    
    pygame.quit()
    
if __name__ == "__main__":
    main()