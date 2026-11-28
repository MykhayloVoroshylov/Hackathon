import pygame
from letter import Letter
from clock import MidnightClock
from ui import make_button, draw_button
from settings import WHITE, GREEN, RED, WIDTH, HEIGHT

def show_letter(screen, letter):
    
    screen.fill((0, 0, 0))  # Clear the screen with black
    letter.draw(screen)     # Draw the letter
    pygame.display.flip()   # Update the display
    
def _gameplay_(screen, bg, font, score, letter, clock, assembler, delta_time, keys, events):
    screen.blit(bg, (0, 0))
    screen.blit(font.render(f"Score: {score}", True, WHITE), (300, 10))

    letter.update(delta_time)
    letter.draw(screen)

    #assembler.update(keys)

    box_x_positions = (20, 85, 150, 215)
    categories = ("head", "torso", "arms", "legs")
    box_rects = {}
    for category, x in zip(categories, box_x_positions):
        box = assembler.boxes[category]
        rect = box.get_rect(midbottom=(x + box.get_width() // 2, 330))
        box_rects[category] = rect
        screen.blit(box, rect)
        selected = assembler.selected[category]
        label = pygame.font.Font(None, 18).render(selected or "Click", True, WHITE)
        screen.blit(label, label.get_rect(center=(rect.centerx, rect.bottom - 12)))

    combine_button = make_button("Combine", (500, 300), pygame.font.Font(None, 22), WHITE, RED, 120, 42)
    mouse_pos = pygame.mouse.get_pos()

    for event in events:
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for category, rect in box_rects.items():
                if rect.collidepoint(event.pos):
                    assembler.cycle(category)
            if combine_button["rect"].collidepoint(event.pos):
                matches = sum(
                    1 for category in categories
                    if assembler.selected[category] == letter.wish[category]
                )
                if matches >= 3:
                    score += 1
                letter = Letter(letter.font, letter.box_rect)

    assembler.draw(screen, pygame.font.Font(None, 18))
    draw_button(screen, combine_button, mouse_pos, GREEN)

    is_midnight = clock.update(delta_time)
    clock.draw(screen)

    if is_midnight:
        return "GAME_OVER", score, letter, clock, assembler
    return "PLAYING", score, letter, clock, assembler


    
