import math
import pygame


STYLES = ("Alien", "Barbie", "Buff", "Monkey")
PART_DIR = "assets/images/toy-parts"
BOX_DIR = "assets/images/boxes"


def load_parts():
    names = {
        "head": "toy-factory-part-{style}-head.png",
        "torso": "toy-factory-part-{style}-torso.png",
        "arms": "toy-factory-part-{style}-arms.png",
        "legs": "toy-factory-part-{style}-legs.png",
    }
    parts = {category: {} for category in names}

    for category, template in names.items():
        if category == "legs" and template == "toy-factory-part-{style}-legs.png":
            pass
        for style in STYLES:
            style_name = "Buff" if style == "Buff" else style.lower()
            filename = template.format(style=style_name)
            if style == "Monkey" and category == "torso":
                filename = "toy-factory-part-monkey-torsos.png"
            path = f"{PART_DIR}/{filename}"
            try:
                image = pygame.image.load(path).convert_alpha()
            except pygame.error:
                print(f"Image introuvable : {path}")
                image = pygame.Surface((18, 18), pygame.SRCALPHA)
            parts[category][style] = pygame.transform.scale_by(image, 4)
    return parts


def load_boxes():
    boxes = {}
    box_names = {
        "head": "toy-factory-box-heads.png",
        "torso": "toy-factory-box-torsos.png",
        "arms": "toy-factory-box-arms.png",
        "legs": "toy-factory-box-legs.png",
    }
    for category, filename in box_names.items():
        path = f"{BOX_DIR}/{filename}"
        boxes[category] = pygame.image.load(path).convert_alpha()
    return boxes


class ToyAssembler:
    def __init__(self, x=390, y=245):
        self.x = x
        self.y = y
        self.speed = 4
        self.angle = 0
        self.parts = load_parts()
        self.boxes = load_boxes()
        self.selected = {category: None for category in ("head", "torso", "arms", "legs")}

    def cycle(self, category):
        current = self.selected[category]
        index = STYLES.index(current) - 1 if current in STYLES else 0
        self.selected[category] = STYLES[index]

    # def update(self, keys):
    #     moving = False
    #     if keys[pygame.K_LEFT] or keys[pygame.K_a]:
    #         self.x -= self.speed
    #         moving = True
    #     if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
    #         self.x += self.speed
    #         moving = True
    #     if keys[pygame.K_UP] or keys[pygame.K_w]:
    #         self.y -= self.speed
    #         moving = True
    #     if keys[pygame.K_DOWN] or keys[pygame.K_s]:
    #         self.y += self.speed
    #         moving = True

    #     self.x = max(300, min(610, self.x))
    #     self.y = max(210, min(300, self.y))
    #     if moving:
    #         self.angle = (self.angle + 3) % 360

    def draw(self, screen, font):
        swing = 8 * math.sin(math.radians(self.angle))

        head = self.parts["head"].get(self.selected["head"])
        torso = self.parts["torso"].get(self.selected["torso"])
        arms = self.parts["arms"].get(self.selected["arms"])
        legs = self.parts["legs"].get(self.selected["legs"])

        if torso:
            torso_rect = torso.get_rect(center=(self.x, self.y))
        else:
            torso_rect = pygame.Rect(self.x - 36, self.y - 32, 72, 64)

        if arms:
            screen.blit(arms, arms.get_rect(center=(self.x, torso_rect.centery+10)))
        if torso:
            screen.blit(torso, torso_rect)
        else:
            pygame.draw.rect(screen, (90, 90, 90), torso_rect, 2)

        if head:
            if STYLES.index(self.selected["head"]) == 1:  # Barbie style head
                screen.blit(head, head.get_rect(midbottom=(self.x - 4, torso_rect.top + 7)))
            else:
                screen.blit(head, head.get_rect(midbottom=(self.x, torso_rect.top + 7)))
        if legs:
            screen.blit(legs, legs.get_rect(midtop=(self.x + swing, torso_rect.bottom - 3)))

        for category, style in self.selected.items():
            if style:
                label = font.render(style, True, (255, 255, 255))
                screen.blit(label, label.get_rect(center=(self.x, torso_rect.bottom + 28)))
                break
