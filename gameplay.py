import pygame
from letter import Letter
from clock import MidnightClock

WHITE = (255, 255, 255)

def show_letter(screen, letter):
    
    screen.fill((0, 0, 0))  # Clear the screen with black
    letter.draw(screen)     # Draw the letter
    pygame.display.flip()   # Update the display
    
def _gameplay_(screen, bg, font, score, letter, clock, delta_time):
    screen.blit(bg, (0, 0))
    screen.blit(font.render(f"Score: {score}", True, WHITE), (300, 10))

    letter.update(delta_time)
    letter.draw(screen)

    is_midnight = clock.update(delta_time)
    clock.draw(screen)

    if is_midnight:
        return "GAME_OVER"
    return "PLAYING"


    
