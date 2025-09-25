# racing_game.py
# Simple Racing Game using pygame
import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 600, 700
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racing Game 🚗")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
ROAD_GRAY = (50, 50, 50)
LINE_YELLOW = (255, 255, 0)

# Clock and font
FPS = 60
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)

# Car settings
CAR_WIDTH, CAR_HEIGHT = 60, 100
player_car = pygame.image.load(pygame.font.get_default_font())  # fallback image
player_car = pygame.Surface((CAR_WIDTH, CAR_HEIGHT))
player_car.fill((0, 200, 0))  # green car

enemy_car = pygame.Surface((CAR_WIDTH, CAR_HEIGHT))
enemy_car.fill((200, 0, 0))  # red car

def draw_window(player_rect, enemies, score):
    WIN.fill(ROAD_GRAY)

    # Draw road lines
    for y in range(0, HEIGHT, 40):
        pygame.draw.rect(WIN, LINE_YELLOW, (WIDTH//2 - 5, y, 10, 20))

    # Draw player
    WIN.blit(player_car, player_rect.topleft)

    # Draw enemies
    for e in enemies:
        WIN.blit(enemy_car, e.topleft)

    # Draw score
    score_text = font.render(f"Score: {score}", True, WHITE)
    WIN.blit(score_text, (10, 10))

    pygame.display.update()

def main():
    run = True
    score = 0

    # Player car position
    player_rect = pygame.Rect(WIDTH//2 - CAR_WIDTH//2, HEIGHT - CAR_HEIGHT - 10, CAR_WIDTH, CAR_HEIGHT)

    # Enemy cars
    enemies = []
    enemy_timer = 0

    while run:
        clock.tick(FPS)

        # Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                sys.exit()

        # Keys
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_rect.left > 100:
            player_rect.x -= 5
        if keys[pygame.K_RIGHT] and player_rect.right < WIDTH - 100:
            player_rect.x += 5

        # Enemy logic
        enemy_timer += 1
        if enemy_timer > 50:
            enemy_x = random.choice([150, 250, 350])
            enemy_rect = pygame.Rect(enemy_x, -CAR_HEIGHT, CAR_WIDTH, CAR_HEIGHT)
            enemies.append(enemy_rect)
            enemy_timer = 0

        for e in enemies[:]:
            e.y += 5
            if e.y > HEIGHT:
                enemies.remove(e)
                score += 1
            if e.colliderect(player_rect):
                # Crash
                crash_text = font.render("💥 CRASH! Game Over 💥", True, (255, 0, 0))
                WIN.blit(crash_text, (WIDTH//2 - crash_text.get_width()//2, HEIGHT//2))
                pygame.display.update()
                pygame.time.delay(2000)
                run = False

        draw_window(player_rect, enemies, score)

if __name__ == "__main__":
    main()
                                              