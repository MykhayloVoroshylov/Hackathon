import asyncio
import pygame
from clock import MidnightClock
from gameplay import _gameplay_, Letter
from ui import draw_button, make_button, render_multiline, build_background, draw_letter_box
from settings import WHITE, BLACK, RED, GREEN, WIDTH, HEIGHT
from motion import ToyAssembler
import os
import sys

if hasattr(sys, "_MEIPASS"):
    os.chdir(sys._MEIPASS)

pygame.init()
fps = pygame.time.Clock()

icon = pygame.image.load('assets/images/toy-factory-icon.png')
pygame.display.set_icon(icon)

# Keep screen and background dimensions matching
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED)

bg = build_background()  # Preload background layers

bg_sound = pygame.mixer.Sound('assets/audio/toy-factory-soundtrack.wav')


title = "Toy Factory"
font = pygame.font.Font("assets/fonts/VCR_OSD_MONO.ttf", 24)
medium_font = pygame.font.Font("assets/fonts/VCR_OSD_MONO.ttf", 16)
small_font = pygame.font.Font("assets/fonts/VCR_OSD_MONO.ttf", 12)

def reset_game(small_font, font, letter_box):
    new_letter = Letter(small_font, letter_box)
    new_clock = MidnightClock(font, (520, 20), start_hour=0, speed_minutes_per_sec=3.0)
    assembler = ToyAssembler()
    return 0, new_letter, new_clock, assembler  # score, letter, clock, assembler

async def main():
    running = True
    state = "MENU"  # Switch between "MENU" and "PLAYING"
    start_button = make_button("Start Game", (WIDTH // 2 - 100, HEIGHT // 2 - 50), font, WHITE, RED, 240, 60)
    instructions_button = make_button("How to Play", (WIDTH // 2 - 100, HEIGHT // 2 + 30), font, WHITE, RED, 240, 60)
    return_button = make_button("Back to Menu", (WIDTH // 2 - 100, HEIGHT - 80), medium_font, WHITE, RED, 240, 60)
    restart_button = make_button("Restart Game", (WIDTH // 2 - 100, HEIGHT // 2 + 30), font, WHITE, RED, 240, 60)

    instructions_text = (
    "HOW TO PLAY: "
    "It's almost Christmas Eve! Read each child's letter and build matching dolls before midnight. "
    "Click the four part boxes to cycle through styles, and click Combine. "
    f"Match at least 75% of the wish (3 out of 4 parts) to score!"
    )
    instructions_box = pygame.Rect(20, 30, WIDTH - 40, 210)
    instruction_lines = render_multiline(instructions_text, small_font, WHITE, instructions_box.width - 20)

    game_over_box = pygame.Rect(WIDTH // 2 - 220, 55, 440, 120)


    letter_box = pygame.Rect(15, 15, 230, 120)
    current_letter = Letter(small_font, letter_box)
    clock = MidnightClock(font, (520, 20), start_hour=0, speed_minutes_per_sec=3.0)
    assembler = ToyAssembler()
    
    delta_time = 0.0
    while running:
        bg_sound.play()
        delta_time = fps.tick(60) / 1000.0
        mouse_pos = pygame.mouse.get_pos()
        # 1. Handle Events
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:  # left click
                if state == "MENU":
                    if start_button["rect"].collidepoint(event.pos):
                        score, current_letter, clock, assembler = reset_game(small_font, font, letter_box)
                        state = "PLAYING"
                    elif instructions_button["rect"].collidepoint(event.pos):
                        state = "INSTRUCTIONS"
                elif state == "INSTRUCTIONS":
                    if return_button["rect"].collidepoint(event.pos):
                        state = "MENU"
                elif state == "GAME_OVER":
                    if restart_button["rect"].collidepoint(event.pos):
                        score, current_letter, clock, assembler = reset_game(small_font, font, letter_box)
                        state = "PLAYING"
                    elif return_button["rect"].collidepoint(event.pos):
                        state = "MENU"

        # 2. Update & Draw based on current state
        if state == "MENU":
            screen.blit(bg, (0, 0))
            text_surface = font.render(title, True, WHITE)
            text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 100))
            screen.blit(text_surface, text_rect)

            draw_button(screen, start_button, mouse_pos, GREEN)
            draw_button(screen, instructions_button, mouse_pos, GREEN)
                        
        elif state == "PLAYING":
            state, score, current_letter, clock, assembler = _gameplay_(
                screen, bg, font, score, current_letter, clock, assembler,
                delta_time, pygame.key.get_pressed(), events
            )
        
        elif state == "INSTRUCTIONS":
            screen.blit(bg, (0, 0))
            draw_letter_box(screen, instructions_box, instruction_lines, small_font)
            draw_button(screen, return_button, mouse_pos, GREEN)

        elif state == "GAME_OVER":
            screen.blit(bg, (0, 0))
            draw_letter_box(screen, game_over_box)

            over_surf = font.render("MIDNIGHT! SHIFT OVER", True, RED)
            score_surf = medium_font.render(f"Dolls Completed: {score}", True, WHITE)
            screen.blit(over_surf, over_surf.get_rect(center=(WIDTH // 2, 90)))
            screen.blit(score_surf, score_surf.get_rect(center=(WIDTH // 2, 145)))
            draw_button(screen, restart_button, mouse_pos, GREEN)
            draw_button(screen, return_button, mouse_pos, GREEN)

        # 3. Refresh display & yield to browser
        pygame.display.update()
        await asyncio.sleep(0)

asyncio.run(main())
