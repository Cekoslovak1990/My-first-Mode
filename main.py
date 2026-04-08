import pygame
import sys

# Initialize Pygame
pygame.init()

# Set up display
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Fuel Tank with Czech Flag")

# Load Czech flag texture
czech_flag = pygame.Surface((200, 100))
czech_flag.fill((255, 255, 255))  # White
pygame.draw.rect(czech_flag, (0, 0, 255), (0, 0, 100, 100))  # Blue
pygame.draw.rect(czech_flag, (255, 0, 0), (100, 0, 100, 100))  # Red
pygame.draw.polygon(czech_flag, (255, 255, 255), [(0, 0), (0, 100), (50, 50)])  # White triangle

# Run the game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Fill the screen with a color
    screen.fill((0, 128, 0)) # Green background
    # Draw the fuel tank (Czech flag) on the screen
    screen.blit(czech_flag, (300, 250))  # Position it at the center

    # Update the display
    pygame.display.flip()