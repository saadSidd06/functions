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

#---------------DRAWING FUNCTION-----------------

# Set the width and height of the screen
size=[700,500]
screen=pygame.display.set_mode(size)

pygame.display.set_caption("Cool Game")

# Loop until the user clicks the close button.
done = False

# Used to manage how fast the screen updates
clock=pygame.time.Clock()


def draw_face(color, x_value, y_value, mood):
    pygame.draw.circle(screen, color, (x_value, y_value), 200)
    pygame.draw.circle(screen, BLACK, (x_value - 100, y_value - 35), 35)
    pygame.draw.circle(screen, BLACK, (x_value + 80, y_value - 35), 35)
    pygame.draw.circle(screen, WHITE, (x_value + 95, y_value - 45), 10)
    pygame.draw.circle(screen, WHITE, (x_value - 85, y_value - 45), 10)
    pygame.draw.rect(screen, BLACK, [x_value - 150, y_value - 100, 100, 20], 0)
    pygame.draw.rect(screen, BLACK, [x_value + 30, y_value - 100, 100, 20], 0)
    if mood == True:
        pygame.draw.arc(screen, BLACK, [x_value - 110, y_value - 45, 200, 150], math.pi, 2 * math.pi, 25)
    else:
        pygame.draw.arc(screen, BLACK, [x_value - 110, y_value + 20, 200, 150], 2 * math.pi, math.pi, 25)


# -------------- Main Program Loop --------------
while done==False:
    # Event Processing
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done=True

    # Game logic should go here 
    # Clears screen to white

    screen.fill(WHITE)

    # Drawing code should go here
    draw_face("RED", 100, 100, False)
    draw_face("YELLOW", 400, 150, False)
    draw_face("GREEN", 325, 400, True)

    clock.tick(20)
    pygame.display.flip()

    #done=True


#pygame.quit()