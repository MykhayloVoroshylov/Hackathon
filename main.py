import asyncio
import pygame
from random import randint
from gameplay import _gameplay_, Letter
pygame.init()
fps = pygame.time.Clock()

# Keep screen and background dimensions matching
WIDTH, HEIGHT = 640, 360
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED)

# Change "bg.png" to your background image
#bg = pygame.image.load("bg.png").convert()
bg = pygame.Surface((WIDTH, HEIGHT))
bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

# 4 of each part, total 256 combinations
head_parts = [] 
torso_parts = []
legs_parts = []
arms_parts = []

score = 0

title = "Make a Character Game"
font = pygame.font.Font("assets/fonts/VCR_OSD_MONO.ttf", 24)
medium_font = pygame.font.Font("assets/fonts/VCR_OSD_MONO.ttf", 16)
small_font = pygame.font.Font("assets/fonts/VCR_OSD_MONO.ttf", 12)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)



def draw_button(screen, button, mouse_pos, hover_color):
    # Pick green if hovering, otherwise use the button's default red
    color = hover_color if button["rect"].collidepoint(mouse_pos) else button["bg"]
    
    pygame.draw.rect(screen, color, button["rect"])
    screen.blit(button["surf"], button["text_rect"])

def make_button(text, pos, font, text_color, bg_color, width=200, height=60):
    # make a fixed rectangle
    rect = pygame.Rect(pos[0], pos[1], width, height)
    # render text
    text_surf = font.render(text, True, text_color)
    text_rect = text_surf.get_rect(center=rect.center)
    return {"rect": rect, "surf": text_surf, "text_rect": text_rect, "bg": bg_color}

def render_multiline(text, font, color, max_width):
    words = text.split(' ')
    lines = []
    current_line = ""

    for word in words:
        test_line = current_line + word + " "
        # Check how wide this line would be
        if font.size(test_line)[0] <= max_width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word + " "
    lines.append(current_line)  # last line

    # Render each line as a surface
    rendered_lines = [font.render(line, True, color) for line in lines]
    return rendered_lines

async def main():
    running = True
    state = "MENU"  # Switch between "MENU" and "PLAYING"
    start_button = make_button("Start Game", (WIDTH // 2 - 100, HEIGHT // 2 - 50), font, WHITE, RED, 240, 60)
    instructions_button = make_button("How to Play", (WIDTH // 2 - 100, HEIGHT // 2 + 30), font, WHITE, RED, 240, 60)
    return_button = make_button("Back to Menu", (WIDTH // 2 - 100, HEIGHT - 80), medium_font, WHITE, RED, 240, 60)

    instructions_text = (
    "HOW TO PLAY: "
    "It's almost Christmas Eve! Read each child's letter and build matching dolls before midnight. "
    "Drag a head, torso, arms, and legs to the assembly station, then click Combine. "
    f"Match at least 75% of the wish (3 out of 4 parts) to score!"
    )
    instruction_lines = render_multiline(instructions_text, small_font, WHITE, WIDTH - 60)

    letter_box = pygame.Rect(15, 15, 230, 110)
    current_letter = Letter(small_font, letter_box)
    
    delta_time = 0.0
    while running:
        delta_time = fps.tick(60) / 1000.0
        mouse_pos = pygame.mouse.get_pos()
        # 1. Handle Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:  # left click
                if state == "MENU":
                    if start_button["rect"].collidepoint(event.pos):
                        state = "PLAYING"
                    elif instructions_button["rect"].collidepoint(event.pos):
                        state = "INSTRUCTIONS"
                elif state == "INSTRUCTIONS":
                    if return_button["rect"].collidepoint(event.pos):
                        state = "MENU"


        # 2. Update & Draw based on current state
        if state == "MENU":
            screen.fill(BLACK)
            text_surface = font.render(title, True, WHITE)
            text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 100))
            screen.blit(text_surface, text_rect)

            # Draw menu buttons/text here
            draw_button(screen, start_button, mouse_pos, GREEN)
            draw_button(screen, instructions_button, mouse_pos, GREEN)
                        
        elif state == "PLAYING":
            _gameplay_(screen, bg, font, score, current_letter, delta_time)
            # Draw character parts and score here
        
        elif state == "INSTRUCTIONS":
            screen.fill(BLACK)
            y_offset = 40
            for line_surf in instruction_lines:
                screen.blit(line_surf, (30, y_offset))
                y_offset += 26
            draw_button(screen, return_button, mouse_pos, GREEN)

        # 3. Refresh display & yield to browser
        pygame.display.update()
        await asyncio.sleep(0)
        fps.tick(60)

asyncio.run(main())
