import random
import sys
import pygame

# Initialize Pygame
pygame.init()

# Screen & grid settings
WIDTH, HEIGHT = 600, 600
CELL_SIZE = 20
FPS_START = 10

# Colors (R, G, B)
BLACK = (18, 18, 24)
GRID_COLOR = (28, 28, 38)
SNAKE_HEAD = (74, 222, 128)
SNAKE_BODY = (34, 197, 94)
FOOD_COLOR = (248, 113, 113)
WHITE = (248, 250, 252)
GRAY = (148, 163, 184)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()
font_large = pygame.font.SysFont("arial", 42, bold=True)
font_medium = pygame.font.SysFont("arial", 22)
font_small = pygame.font.SysFont("arial", 18)


def random_food_position(snake):
    while True:
        x = random.randrange(0, WIDTH, CELL_SIZE)
        y = random.randrange(0, HEIGHT, CELL_SIZE)
        if (x, y) not in snake:
            return (x, y)


def draw_grid():
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))


def game_over_screen(score, high_score):
    while True:
        screen.fill(BLACK)

        over_text = font_large.render("GAME OVER", True, FOOD_COLOR)
        score_text = font_medium.render(f"Score: {score}   |   Best: {high_score}", True, WHITE)
        hint_text = font_small.render("Press SPACE or ENTER to play again, or ESC to quit", True, GRAY)

        screen.blit(over_text, over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50)))
        screen.blit(score_text, score_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 5)))
        screen.blit(hint_text, hint_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 55)))
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_RETURN):
                    return
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
        clock.tick(15)


def run_game():
    high_score = 0

    while True:
        start_x = (WIDTH // 2 // CELL_SIZE) * CELL_SIZE
        start_y = (HEIGHT // 2 // CELL_SIZE) * CELL_SIZE
        snake = [
            (start_x, start_y),
            (start_x - CELL_SIZE, start_y),
            (start_x - 2 * CELL_SIZE, start_y),
        ]
        direction = (CELL_SIZE, 0)
        next_direction = direction
        food = random_food_position(snake)
        score = 0

        alive = True
        while alive:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_UP, pygame.K_w) and direction != (0, CELL_SIZE):
                        next_direction = (0, -CELL_SIZE)
                    elif event.key in (pygame.K_DOWN, pygame.K_s) and direction != (0, -CELL_SIZE):
                        next_direction = (0, CELL_SIZE)
                    elif event.key in (pygame.K_LEFT, pygame.K_a) and direction != (CELL_SIZE, 0):
                        next_direction = (-CELL_SIZE, 0)
                    elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != (-CELL_SIZE, 0):
                        next_direction = (CELL_SIZE, 0)

            direction = next_direction
            head_x, head_y = snake[0]
            new_head = (head_x + direction[0], head_y + direction[1])

            # Wall collision
            if new_head[0] < 0 or new_head[0] >= WIDTH or new_head[1] < 0 or new_head[1] >= HEIGHT:
                alive = False
                break

            ate_food = new_head == food
            body_to_check = snake if ate_food else snake[:-1]

            # Self collision
            if new_head in body_to_check:
                alive = False
                break

            snake.insert(0, new_head)
            if ate_food:
                score += 1
                high_score = max(high_score, score)
                food = random_food_position(snake)
            else:
                snake.pop()

            # Render frame
            screen.fill(BLACK)
            draw_grid()

            # Draw food
            pygame.draw.rect(screen, FOOD_COLOR, (food[0] + 2, food[1] + 2, CELL_SIZE - 4, CELL_SIZE - 4), border_radius=4)

            # Draw snake
            for i, (x, y) in enumerate(snake):
                color = SNAKE_HEAD if i == 0 else SNAKE_BODY
                pygame.draw.rect(screen, color, (x + 1, y + 1, CELL_SIZE - 2, CELL_SIZE - 2), border_radius=4)

            # Draw HUD
            hud = font_medium.render(f"Score: {score}  Best: {high_score}", True, WHITE)
            screen.blit(hud, (12, 10))

            pygame.display.flip()
            speed = FPS_START + (score // 3)
            clock.tick(speed)

        game_over_screen(score, high_score)


if __name__ == "__main__":
    run_game()