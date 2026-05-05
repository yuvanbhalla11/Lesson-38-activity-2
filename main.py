import pygame

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Custom Event - Color Change")

# Define sprites (rectangles)
sprite1 = pygame.Rect(150, 150, 80, 80)
sprite2 = pygame.Rect(350, 150, 80, 80)

# Initial colors
color1 = (255, 0, 0)   # Red
color2 = (0, 0, 255)   # Blue

# Create custom event
CHANGE_COLOR = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_COLOR, 1000)  # Trigger every 1 second

# Game loop
running = True
clock = pygame.time.Clock()

while running:
    screen.fill((0, 0, 0))  # Background black

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Handle custom event
        if event.type == CHANGE_COLOR:
            # Change to random colors
            color1 = (pygame.time.get_ticks() % 255,
                      100,
                      200)
            color2 = (100,
                      pygame.time.get_ticks() % 255,
                      150)

    # Draw sprites
    pygame.draw.rect(screen, color1, sprite1)
    pygame.draw.rect(screen, color2, sprite2)

    pygame.display.update()
    clock.tick(60)

pygame.quit()