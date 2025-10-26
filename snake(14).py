import pygame
import random
import sys

pygame.init()

# --- Game settings ---
WIDTH, HEIGHT = 1080, 1090
CELL_SIZE = 25
FPS = 7

# Colors
BG_COLOR = (0, 155, 0)       # green background
SNAKE_COLOR = (0, 100, 0)    # darker green snake
FOOD_COLOR = (255, 0, 0)     # red food
FOOD_OUTLINE = (0, 0, 0)     # black outline for apple
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 150, 255)
YELLOW = (255, 255, 100)
PURPLE = (180, 0, 255)
GREEN_BTN = (0, 200, 0)
RED_BTN = (255, 50, 50)

# Define space for controls
CONTROL_AREA_HEIGHT = 300
GAME_HEIGHT = HEIGHT - CONTROL_AREA_HEIGHT

# Screen setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🐍 Snake Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont("consolas", 36)

def draw_text(text, color, x, y, center=False):
    text_surface = font.render(text, True, color)
    if center:
        rect = text_surface.get_rect(center=(x, y))
        screen.blit(text_surface, rect)
    else:
        screen.blit(text_surface, [x, y])

# --- Button drawing ---
def draw_button(rect, text, color1, color2):
    pygame.draw.rect(screen, color1, rect, border_radius=15)
    pygame.draw.rect(screen, color2, rect, 5, border_radius=15)
    draw_text(text, WHITE, rect.centerx, rect.centery - 5, center=True)

# --- Touch Buttons ---
button_size = 150  # bigger buttons
button_gap = 1   # smaller gap
bottom_y = HEIGHT - (button_size + 0.001)

btn_left = pygame.Rect(WIDTH // 2 - (button_size * 2), bottom_y, button_size, button_size)
btn_right = pygame.Rect(WIDTH // 2 + button_size, bottom_y, button_size, button_size)
btn_up = pygame.Rect(WIDTH // 2 - button_size // 2, bottom_y - button_size - button_gap, button_size, button_size)
btn_down = pygame.Rect(WIDTH // 2 - button_size // 2, bottom_y + button_size + button_gap, button_size, button_size)

def start_screen():
    while True:
        screen.fill(BG_COLOR)
        draw_text("🐍 Snake Game 🐍", WHITE, WIDTH // 2, HEIGHT // 2 - 150, center=True)
        play_button = pygame.Rect(WIDTH // 2 - 150, HEIGHT // 2, 300, 100)
        draw_button(play_button, "PLAY", GREEN_BTN, BLUE)
        draw_text("Tap PLAY to start", YELLOW, WIDTH // 2, HEIGHT // 2 + 120, center=True)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                if play_button.collidepoint(mx, my):
                    return

def game_loop():
    snake = [[150, 150], [125, 150], [100, 150]]
    direction = "RIGHT"

    food = [random.randrange(0, WIDTH // CELL_SIZE) * CELL_SIZE,
            random.randrange(0, GAME_HEIGHT // CELL_SIZE) * CELL_SIZE]

    score = 0
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                if btn_up.collidepoint(mx, my) and direction != "DOWN":
                    direction = "UP"
                elif btn_down.collidepoint(mx, my) and direction != "UP":
                    direction = "DOWN"
                elif btn_left.collidepoint(mx, my) and direction != "RIGHT":
                    direction = "LEFT"
                elif btn_right.collidepoint(mx, my) and direction != "LEFT":
                    direction = "RIGHT"

        # Move snake
        head = list(snake[0])
        if direction == "UP":
            head[1] -= CELL_SIZE
        elif direction == "DOWN":
            head[1] += CELL_SIZE
        elif direction == "LEFT":
            head[0] -= CELL_SIZE
        elif direction == "RIGHT":
            head[0] += CELL_SIZE
        snake.insert(0, head)

        # Eat food
        if head == food:
            score += 1
            food = [random.randrange(0, WIDTH // CELL_SIZE) * CELL_SIZE,
                    random.randrange(0, GAME_HEIGHT // CELL_SIZE) * CELL_SIZE]
        else:
            snake.pop()

        # Collision with walls or self
        if (head[0] < 0 or head[0] >= WIDTH or
            head[1] < 0 or head[1] >= GAME_HEIGHT or
            head in snake[1:]):
            return game_over_screen(score)

        # --- Drawing ---
        screen.fill(BG_COLOR)

        # Draw border (optional)
        pygame.draw.rect(screen, YELLOW, (0, 0, WIDTH, GAME_HEIGHT), 5)

        # Draw snake
        for block in snake:
            pygame.draw.rect(screen, SNAKE_COLOR, (block[0], block[1], CELL_SIZE, CELL_SIZE))
            pygame.draw.rect(screen, BLACK, (block[0], block[1], CELL_SIZE, CELL_SIZE), 1)

        # Draw food with black outline
        pygame.draw.rect(screen, FOOD_COLOR, (food[0], food[1], CELL_SIZE, CELL_SIZE))
        pygame.draw.rect(screen, FOOD_OUTLINE, (food[0], food[1], CELL_SIZE, CELL_SIZE), 2)

        # Draw score
        draw_text(f"Score: {score}", WHITE, 20, 20)

        # Draw control buttons under the game box
        draw_button(btn_left, "←", BLUE, PURPLE)
        draw_button(btn_right, "→", BLUE, PURPLE)
        draw_button(btn_up, "↑", BLUE, PURPLE)
        draw_button(btn_down, "↓", BLUE, PURPLE)

        pygame.display.update()
        clock.tick(FPS + score // 3)

def game_over_screen(score):
    while True:
        screen.fill(BG_COLOR)
        draw_text("💀 GAME OVER 💀", RED_BTN, WIDTH // 2, HEIGHT // 2 - 150, center=True)
        draw_text(f"Final Score: {score}", YELLOW, WIDTH // 2, HEIGHT // 2 - 60, center=True)

        play_again_button = pygame.Rect(WIDTH // 2 - 200, HEIGHT // 2 + 30, 400, 100)
        draw_button(play_again_button, "PLAY AGAIN", GREEN_BTN, BLUE)

        exit_button = pygame.Rect(WIDTH // 2 - 200, HEIGHT // 2 + 150, 400, 100)
        draw_button(exit_button, "EXIT", RED_BTN, PURPLE)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                if play_again_button.collidepoint(mx, my):
                    game_loop()
                    return
                elif exit_button.collidepoint(mx, my):
                    pygame.quit()
                    sys.exit()

# --- Main ---
start_screen()
game_loop()