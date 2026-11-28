import pygame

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
