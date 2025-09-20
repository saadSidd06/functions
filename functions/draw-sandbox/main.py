# Import a library of functions called 'pygame'
import pygame
# Import Math Functions
import math
# Initialize the game engine
pygame.init()

# Define some colors and values
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
DARKGREEN = (1, 50, 32)


# Set the width and height of the screen
size=[700,500]
screen=pygame.display.set_mode(size)

pygame.display.set_caption("Cool Game")


# Loop until the user clicks the close button.
done = False

# Used to manage how fast the screen updates
clock=pygame.time.Clock()

# -------------- Main Program Loop --------------
while done==False:
    # Event Processing
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done=True

    # Game logic should go here 
    # Clears screen to white

    screen.fill(WHITE) 
    for x in range(0, 1000, 20):
        pygame.draw.circle(screen, DARKGREEN, (330, 220), 200)
        pygame.draw.circle(screen, GREEN, (350, 200), 200)
        pygame.draw.line(screen, YELLOW, [x,0], [x, 400], 5)
        pygame.draw.rect(screen, BLACK, [205, 100, 100, 20], 0)
        pygame.draw.rect(screen, BLACK, [395, 100, 100, 20], 0)
        pygame.draw.arc(screen, BLACK, [245, 155, 200, 150], math.pi, 2 * math.pi, 25)
        pygame.draw.circle(screen, BLACK, (250, 165), 35)
        pygame.draw.circle(screen, BLACK, (430, 165), 35)
        pygame.draw.circle(screen, WHITE, (440, 145), 10)
        pygame.draw.circle(screen, WHITE, (255, 145), 10)
        # Draw Text
        font = pygame.font.SysFont('Calibri', 70, True, False)
        text = font.render("FIRE IN THE HOLE", True, RED)
        screen.blit(text, [100, 419])

    pygame.display.flip()

    # Drawing code should go here

clock.tick(20)

pygame.quit()