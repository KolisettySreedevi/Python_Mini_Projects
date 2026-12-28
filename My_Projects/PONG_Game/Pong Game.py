import pygame
import sys
import random

pygame.init()

# Screen dimensions
width, height = 800, 600
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Pong Game")

# Colors
black = (0, 0, 0)
white = (255, 255, 255)

# Paddle dimensions
paddle_width = 10
paddle_height = 100

# Ball properties
ball_radius = 7
ball_speed = [4, 4]

# Initial positions
left_paddle_pos = [10, height // 2 - paddle_height // 2]
right_paddle_pos = [width - 20, height // 2 - paddle_height // 2]
ball_pos = [width // 2, height // 2]

# Paddle movement speed
paddle_speed = 6

# Scores
left_score = 0
right_score = 0
winning_score = 5

# Fonts
font = pygame.font.Font(None, 50)
small_font = pygame.font.Font(None, 36)

# Game settings
clock = pygame.time.Clock()
game_over = False


def reset_ball():
    global ball_pos, ball_speed

    ball_pos = [width // 2, height // 2]

    ball_speed = [
        random.choice([-4, 4]),
        random.choice([-4, 4])
    ]


def reset_game():
    global left_score, right_score, game_over

    left_score = 0
    right_score = 0
    game_over = False

    left_paddle_pos[1] = height // 2 - paddle_height // 2
    right_paddle_pos[1] = height // 2 - paddle_height // 2

    reset_ball()


# Game loop
while True:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:

            if game_over and event.key == pygame.K_SPACE:
                reset_game()

    if not game_over:

        # Keyboard controls
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            left_paddle_pos[1] -= paddle_speed

        if keys[pygame.K_s]:
            left_paddle_pos[1] += paddle_speed

        if keys[pygame.K_UP]:
            right_paddle_pos[1] -= paddle_speed

        if keys[pygame.K_DOWN]:
            right_paddle_pos[1] += paddle_speed

        # Keep paddles inside screen
        left_paddle_pos[1] = max(
            0, min(height - paddle_height, left_paddle_pos[1])
        )

        right_paddle_pos[1] = max(
            0, min(height - paddle_height, right_paddle_pos[1])
        )

        # Move the ball
        ball_pos[0] += ball_speed[0]
        ball_pos[1] += ball_speed[1]

        # Top and bottom wall collision
        if ball_pos[1] - ball_radius <= 0:
            ball_speed[1] = abs(ball_speed[1])

        if ball_pos[1] + ball_radius >= height:
            ball_speed[1] = -abs(ball_speed[1])

        # Paddle collision
        left_rect = pygame.Rect(
            left_paddle_pos[0],
            left_paddle_pos[1],
            paddle_width,
            paddle_height
        )

        right_rect = pygame.Rect(
            right_paddle_pos[0],
            right_paddle_pos[1],
            paddle_width,
            paddle_height
        )

        ball_rect = pygame.Rect(
            ball_pos[0] - ball_radius,
            ball_pos[1] - ball_radius,
            ball_radius * 2,
            ball_radius * 2
        )

        if ball_rect.colliderect(left_rect) and ball_speed[0] < 0:
            ball_speed[0] = abs(ball_speed[0])

        if ball_rect.colliderect(right_rect) and ball_speed[0] > 0:
            ball_speed[0] = -abs(ball_speed[0])

        # Scoring
        if ball_pos[0] < 0:
            right_score += 1
            reset_ball()

        if ball_pos[0] > width:
            left_score += 1
            reset_ball()

        # Check winner
        if left_score >= winning_score or right_score >= winning_score:
            game_over = True

    # Clear screen
    window.fill(black)

    # Draw centre line
    pygame.draw.line(
        window, white,
        (width // 2, 0),
        (width // 2, height), 2
    )

    # Draw paddles
    pygame.draw.rect(
        window, white,
        (*left_paddle_pos, paddle_width, paddle_height)
    )

    pygame.draw.rect(
        window, white,
        (*right_paddle_pos, paddle_width, paddle_height)
    )

    # Draw ball
    pygame.draw.circle(window, white, ball_pos, ball_radius)

    # Display scores
    left_text = font.render(str(left_score), True, white)
    right_text = font.render(str(right_score), True, white)

    window.blit(left_text, (width // 4, 30))
    window.blit(right_text, (3 * width // 4, 30))

    # Game over screen
    if game_over:

        if left_score >= winning_score:
            message = "Player 1 Wins!"
        else:
            message = "Player 2 Wins!"

        winner_text = font.render(message, True, white)
        restart_text = small_font.render(
            "Press SPACE to Restart", True, white
        )

        window.blit(
            winner_text,
            winner_text.get_rect(center=(width // 2, height // 2 - 30))
        )

        window.blit(
            restart_text,
            restart_text.get_rect(center=(width // 2, height // 2 + 30))
        )

    # Update display
    pygame.display.flip()

    # Frame rate
    clock.tick(60)
