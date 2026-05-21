import pygame
import random
pygame.init()
# FPS controller
clock = pygame.time.Clock()
WIDTH = 400
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Floppy Bird")

bird_x = 100
bird_y = 300
velocity = 0
gravity = 0.3
jump_strength = 9
# PIPE
pipe_x = WIDTH + 300
pipe_width = 70
pipe_height = random.randint(100, 400)
pipe_gap = 150
pipe_speed = 3

font = pygame.font.SysFont(None, 60)
# Game state
game_over = False
# GAME LOOP
running = True

while running:

    # Run at 60 FPS
    clock.tick(60)
    for event in pygame.event.get():

        # Close window
        if event.type == pygame.QUIT:
            running = False

        # SPACE pressed
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE and not game_over:
                velocity = jump_strength

    if not game_over:

        # Gravity
        velocity -= gravity

        # Move bird
        bird_y -= velocity

        # Move pipe left
        pipe_x -= pipe_speed

        # Reset pipe
        if pipe_x < -pipe_width:

            pipe_x = WIDTH

            # New random height
            pipe_height = random.randint(100, 400)

    # COLLISION BOXES
    bird_rect = pygame.Rect(
        bird_x - 20,
        bird_y - 20,
        40,
        40
    )

    top_pipe_rect = pygame.Rect(
        pipe_x,
        0,
        pipe_width,
        pipe_height
    )

    bottom_pipe_rect = pygame.Rect(
        pipe_x,
        pipe_height + pipe_gap,
        pipe_width,
        HEIGHT
    )
    # COLLISION CHECK
    if bird_rect.colliderect(top_pipe_rect) or bird_rect.colliderect(bottom_pipe_rect):

        game_over = True

    # DRAWING
    # Sky background
    screen.fill((135, 206, 235))

    # Draw bird
    pygame.draw.circle(
        screen,
        (255, 255, 0),
        (bird_x, int(bird_y)),
        20
    )

    # Draw top pipe
    pygame.draw.rect(
        screen,
        (0, 200, 0),
        (
            pipe_x,
            0,
            pipe_width,
            pipe_height
        )
    )

    # Draw bottom pipe
    pygame.draw.rect(
        screen,
        (0, 200, 0),
        (
            pipe_x,
            pipe_height + pipe_gap,
            pipe_width,
            HEIGHT
        )
    )
    if game_over:
        game_over_text = font.render(
            "GAME OVER",
            True,
            (255, 0, 0)
        )
        screen.blit(game_over_text, (70, 250))
    pygame.display.update()
pygame.quit()