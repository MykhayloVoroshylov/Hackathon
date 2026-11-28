import math
import pygame


# Replace these paths with the paths to your actual images.
# You can keep all images in one folder and only change the file names.
IMAGE_PATHS = {
    "head": "assets/chemin_de_ta_tete.png",
    "torso": "assets/chemin_de_ton_torse.png",
    "left_arm": "assets/chemin_de_ton_bras_gauche.png",
    "right_arm": "assets/chemin_de_ton_bras_droit.png",
    "legs": "assets/chemin_de_tes_jambes.png",
}


def load_images():
    images = {}

    for name, path in IMAGE_PATHS.items():
        try:
            images[name] = pygame.image.load(path).convert_alpha()
        except pygame.error:
            print(f"Image introuvable : {path}")
            images[name] = pygame.Surface((1, 1), pygame.SRCALPHA)

    return images


class Body:
    def __init__(self, x, y, images):
        self.x = x
        self.y = y
        self.speed = 4
        self.angle = 0
        self.images = images

    def update(self, keys):
        moving = False

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed
            moving = True
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed
            moving = True
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.y -= self.speed
            moving = True
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.y += self.speed
            moving = True

        self.x = max(100, min(700, self.x))
        self.y = max(150, min(450, self.y))

        if moving:
            self.angle = (self.angle + 3) % 360

    def draw(self, screen):
        head = self.images["head"]
        torso = self.images["torso"]
        left_arm = self.images["left_arm"]
        right_arm = self.images["right_arm"]
        legs = self.images["legs"]

        head_rect = head.get_rect(midbottom=(self.x, self.y - 35))
        torso_rect = torso.get_rect(center=(self.x, self.y))
        legs_rect = legs.get_rect(midtop=(self.x, torso_rect.bottom - 10))

        swing = 12 * math.sin(math.radians(self.angle))

        screen.blit(head, head_rect)
        screen.blit(torso, torso_rect)
        screen.blit(left_arm, left_arm.get_rect(midright=(torso_rect.left, self.y)))
        screen.blit(right_arm, right_arm.get_rect(midleft=(torso_rect.right, self.y)))

        leg_rect = legs_rect.move(int(swing), 0)
        screen.blit(legs, leg_rect)


def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Moving Body")
    clock = pygame.time.Clock()
    images = load_images()
    body = Body(400, 275, images)
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        body.update(pygame.key.get_pressed())
        screen.fill((255, 255, 255))
        body.draw(screen)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
