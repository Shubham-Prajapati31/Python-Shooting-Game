import pygame
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (34, 139, 34)  # Platform color
RED = (255, 0, 0)
YELLOW = (255, 255, 0)  # Yellow for a gradient effect

# Initialize screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Side-Scrolling Gun Shooting Game")

# Clock
clock = pygame.time.Clock()

# Load assets
background_image = pygame.image.load("military_base.png")  # Replace with the path to your background image
background_image = pygame.transform.scale(background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

player_image = pygame.image.load("player.png")  # Replace with the path to your player image
player_image = pygame.transform.scale(player_image, (95, 110))  # Increased size

enemy_images = [
    pygame.image.load("normal_enemy.png"),  # Regular enemy
    pygame.image.load("fast_enemy.png"),  # Fast enemy
    pygame.image.load("tough_enemy.png")  # Tough enemy
]

# Resize enemy images
enemy_images = [pygame.transform.scale(img, (70, 70)) for img in enemy_images]

# Player properties
player_x = 50
player_y = SCREEN_HEIGHT - 200  # Position above the platform
player_width = 80
player_height = 80
player_speed = 5
player_health = 50  # Track player's health

# Bullets
bullets = []
bullet_width = 10
bullet_height = 5
bullet_speed = 7
can_shoot = True

# Enemies
enemies = []
enemy_width = 70
enemy_height = 70

# Platform properties
platform_height = 100

# Score
Score = 0

# Font
font = pygame.font.SysFont(None, 36)

# Functions
def draw_player(x, y):
    screen.blit(player_image, (x, y))

def draw_bullet(x, y):
    pygame.draw.rect(screen, BLACK, (x, y, bullet_width, bullet_height))

def draw_enemy(enemy):
    screen.blit(enemy['image'], (enemy['x'], enemy['y']))
    draw_enemy_health_bar(enemy)

def draw_enemy_health_bar(enemy):
    bar_width = 60
    bar_height = 6
    max_health = enemy['max_health']
    health = enemy['health']
    filled_width = int((health / max_health) * bar_width)

    bar_x = enemy['x'] + (enemy_width - bar_width) // 2
    bar_y = enemy['y'] - 10

    pygame.draw.rect(screen, (0, 0, 0), (bar_x, bar_y, bar_width, bar_height), 2)
    pygame.draw.rect(screen, (0, 255, 0), (bar_x, bar_y, filled_width, bar_height))

def display_score(score):
    text = font.render(f"Score: {score}", True, BLACK)
    text_rect = text.get_rect(topright=(SCREEN_WIDTH - 10, 10))
    screen.blit(text, text_rect)

def draw_platform():
    pygame.draw.rect(screen, GREEN, (0, SCREEN_HEIGHT - platform_height, SCREEN_WIDTH, platform_height))

def draw_health_bar(x, y, health, max_health):
    bar_width = 250
    bar_height = 25
    filled_width = int((health / max_health) * bar_width)

    border_rect = pygame.Rect(x, y, bar_width, bar_height)
    filled_rect = pygame.Rect(x, y, filled_width, bar_height)

    pygame.draw.rect(screen, (0, 0, 0), border_rect, 2)
    pygame.draw.rect(screen, (0, 255, 0), filled_rect)

    health_text = font.render(f"Health: {health}", True, WHITE)
    screen.blit(health_text, (x + (bar_width - health_text.get_width()) // 2, y + bar_height + 5))

def create_enemy():
    enemy_type = random.randint(0, 2)
    if enemy_type == 0:
        speed = 3
        health = 7
    elif enemy_type == 1:
        speed = 4
        health = 6
    else:
        speed = 2
        health = 9

    return {
        'x': SCREEN_WIDTH,
        'y': random.randint(SCREEN_HEIGHT - platform_height - enemy_height, SCREEN_HEIGHT - enemy_height),
        'type': enemy_type,
        'speed': speed,
        'health': health,
        'max_health': health,
        'image': enemy_images[enemy_type]
    }

def show_game_over_screen(score):
    screen.fill(BLACK)
    game_over_text = font.render("GAME OVER", True, RED)
    restart_text = font.render("Press R to Restart or Q to Quit", True, WHITE)
    score_text = font.render(f"Final Score: {score}", True, YELLOW) 
    large_font = pygame.font.Font(None, 100)  # Larger font for "GAME OVER"
    game_over_text = large_font.render("GAME OVER", True, RED) # Larger font for "GAME OVER"
    

    game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 -100))
    restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
    score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))

    screen.blit(game_over_text, game_over_rect)
    screen.blit(score_text, score_rect)
    screen.blit(restart_text, restart_rect)

    pygame.display.flip()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True
                if event.key == pygame.K_q:
                    pygame.quit()
                    exit()

# Main loop
running = True
while running:
    screen.blit(background_image, (0, 0))
    draw_platform()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] and player_y > SCREEN_HEIGHT - platform_height - player_height:
        player_y -= player_speed
    if keys[pygame.K_DOWN] and player_y < SCREEN_HEIGHT - player_height:
        player_y += player_speed

    if keys[pygame.K_SPACE] and can_shoot:
        bullets.append([player_x + player_width, player_y + player_height // 2 - bullet_height // 2])
        can_shoot = False
    if not keys[pygame.K_SPACE]:
        can_shoot = True

    for bullet in bullets[:]:
        bullet[0] += bullet_speed
        if bullet[0] > SCREEN_WIDTH:
            bullets.remove(bullet)

    if random.randint(1, 50) == 1:
        enemies.append(create_enemy())

    for enemy in enemies[:]:
        enemy['x'] -= enemy['speed']
        if enemy['x'] < 0:
            enemies.remove(enemy)

        for bullet in bullets[:]:
            if bullet[0] > enemy['x'] and bullet[0] < enemy['x'] + enemy_width and bullet[1] > enemy['y'] and bullet[1] < enemy['y'] + enemy_height:
                bullets.remove(bullet)
                enemy['health'] -= 2
                if enemy['health'] <= 0:
                    enemies.remove(enemy)
                    Score += 1

        if player_x + player_width > enemy['x'] and player_x < enemy['x'] + enemy_width and player_y + player_height > enemy['y'] and player_y < enemy['y'] + enemy_height:
            enemies.remove(enemy)
            player_health -= 3
            if player_health <= 0:
                if show_game_over_screen(Score):
                    player_health = 50
                    Score = 0
                    bullets.clear()
                    enemies.clear()
                    player_y = SCREEN_HEIGHT - 200
                else:
                    running = False

    draw_player(player_x, player_y)

    for bullet in bullets:
        draw_bullet(bullet[0], bullet[1])

    for enemy in enemies:
        draw_enemy(enemy)

    draw_health_bar(10, 20, player_health, 50)
    display_score(Score)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
