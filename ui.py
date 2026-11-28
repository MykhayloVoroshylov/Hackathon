import pygame
from settings import WIDTH, HEIGHT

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

def build_background():
    # 1. Load each layer with convert_alpha() so white/transparent areas stay clear
    wall_layer = pygame.image.load("assets/images/background-elements/toy-factory-floor.png").convert_alpha()
    table_layer = pygame.image.load("assets/images/background-elements/toy-factory-table.png").convert_alpha()
    tree_layer = pygame.image.load("assets/images/background-elements/toy-factory-tree.png").convert_alpha()

    # 2. Scale all 3 layers to the exact same (WIDTH, HEIGHT) if needed
    wall_layer = pygame.transform.scale(wall_layer, (WIDTH, HEIGHT))
    table_layer = pygame.transform.scale(table_layer, (WIDTH, HEIGHT))
    tree_layer = pygame.transform.scale(tree_layer, (WIDTH, HEIGHT))

    # 3. Bake them onto one single surface in back-to-front order
    combined_bg = pygame.Surface((WIDTH, HEIGHT))
    combined_bg.blit(wall_layer, (0, 0))
    combined_bg.blit(tree_layer, (0, 0))   # Tree sits in the back-right corner
    combined_bg.blit(table_layer, (0, 0))  # Table sits in front of the tree trunk

    return combined_bg
