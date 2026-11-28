import pygame
from settings import WIDTH, HEIGHT


class LetterEnvelope:
    def __init__(self):
        image_dir = "assets/images/background-elements"
        self.closed_image = pygame.image.load(
            f"{image_dir}/toy-factory-letter-closed.png"
        ).convert_alpha()
        self.open_image = pygame.image.load(
            f"{image_dir}/toy-factory-letter-open.png"
        ).convert_alpha()
        self.start_center = self.closed_image.get_rect(topleft=(15, 15)).center
        self.end_center = (300, 120)
        self.duration = 0.8
        self.elapsed = 0.0
        self.is_open = False

    def update(self, dt):
        if self.is_open:
            return
        self.elapsed = min(self.elapsed + dt, self.duration)
        self.is_open = self.elapsed >= self.duration

    def draw(self, screen):
        if self.is_open:
            screen.blit(self.open_image, self.open_image.get_rect(center=self.end_center))
            return

        progress = self.elapsed / self.duration
        eased_progress = 1 - (1 - progress) ** 3
        x = self.start_center[0] + (self.end_center[0] - self.start_center[0]) * eased_progress
        y = self.start_center[1] + (self.end_center[1] - self.start_center[1]) * eased_progress
        screen.blit(self.closed_image, self.closed_image.get_rect(center=(round(x), round(y))))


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


def render_multiline(text, font, color, max_width, bg_color=None):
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
    rendered_lines = [font.render(line, True, color, bg_color) for line in lines]
    return rendered_lines

def build_background():
    # 1. Load each layer with convert_alpha() so white/transparent areas stay clear
    wall_layer = pygame.image.load("assets/images/background-elements/toy-factory-floor.png").convert_alpha()
    table_layer = pygame.image.load("assets/images/background-elements/toy-factory-table.png").convert_alpha()
    tree_layer = pygame.image.load("assets/images/background-elements/toy-factory-tree.png").convert_alpha()
    letters_layer = pygame.image.load("assets/images/background-elements/toy-factory-letterpile.png").convert_alpha()
    # 2. Scale all 3 layers to the exact same (WIDTH, HEIGHT) if needed
    wall_layer = pygame.transform.scale(wall_layer, (WIDTH, HEIGHT))
    table_layer = pygame.transform.scale(table_layer, (WIDTH, HEIGHT))
    tree_layer = pygame.transform.scale(tree_layer, (WIDTH, HEIGHT))
  
    # 3. Bake them onto one single surface in back-to-front order
    combined_bg = pygame.Surface((WIDTH, HEIGHT))
    combined_bg.blit(wall_layer, (0, 0))
    combined_bg.blit(tree_layer, (0, 0))   # Tree sits in the back-right corner
    combined_bg.blit(table_layer, (0, 0))  # Table sits in front of the tree trunk
    combined_bg.blit(letters_layer, (40, 0))  # Letters sit on the table

    return combined_bg


def draw_letter_box(screen, box_rect, line_surfs=None, font=None, padding=10, line_spacing=4):
    pygame.draw.rect(screen, (0, 0, 0), box_rect)
    pygame.draw.rect(screen, (180, 180, 180), box_rect, 2)

    if line_surfs and font:
        y_offset = box_rect.y + padding
        for surf in line_surfs:
            screen.blit(surf, (box_rect.x + padding, y_offset))
            y_offset += font.get_height() + line_spacing
