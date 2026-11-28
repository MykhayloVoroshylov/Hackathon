import pygame
from random import choice
from ui import LetterEnvelope

PART_CLUES = {
    "head": {
        "Alien": ["a bright alien head", "an unusual green alien face"],
        "Barbie": ["a cheerful blonde doll head", "a pretty doll face"],
        "Buff": ["a strong green toy head", "a tough superhero face"],
        "Monkey": ["a cuddly brown monkey head", "a playful monkey face"]
    },
    "torso": {
        "Alien": ["an alien-shaped torso", "a slim blue-green chest"],
        "Barbie": ["a pink doll torso", "a bright fashion-doll chest"],
        "Buff": ["a muscular green torso", "a strong superhero chest"],
        "Monkey": ["a fluffy brown torso", "a cuddly monkey chest"]
    },
    "arms": {
        "Alien": ["blue alien arms", "a pair of alien tentacle arms"],
        "Barbie": ["long tan doll arms", "graceful fashion-doll arms"],
        "Buff": ["strong green superhero arms", "powerful green arms"],
        "Monkey": ["brown monkey arms", "cuddly brown monkey hands"]
    },
    "legs": {
        "Alien": ["long blue alien legs", "thin alien legs"],
        "Barbie": ["pink fashion-doll legs", "slender doll legs"],
        "Buff": ["strong green superhero legs", "heavy green legs"],
        "Monkey": ["brown monkey legs", "cuddly monkey feet"]
    }
}

class Letter:
    def __init__(self, font, box_rect, text_color=(255, 255, 255), word_delay=0.08):
        self.box_rect = box_rect
        self.font = font
        self.text_color = text_color
        self.word_delay = word_delay  # Seconds between each word
        self.timer = 0.0
        self.envelope = LetterEnvelope()
        
        # 1. Pick random target parts & clues
        self.wish = {category: choice(list(options.keys())) for category, options in PART_CLUES.items()}
        head_clue = choice(PART_CLUES["head"][self.wish["head"]])
        torso_clue = choice(PART_CLUES["torso"][self.wish["torso"]])
        arms_clue = choice(PART_CLUES["arms"][self.wish["arms"]])
        legs_clue = choice(PART_CLUES["legs"][self.wish["legs"]])
        
        self.text = (
            f"Dear Santa, please make me a doll with {head_clue} and {torso_clue}! "
            f"Give it {arms_clue} and {legs_clue}!"
        )
        
        # 2. Split into words and start with 0 words visible
        self.words = self.text.split(" ")
        self.visible_words = 0
        self.line_surfs = []

    def update(self, dt):
        if not self.envelope.is_open:
            self.envelope.update(dt)
            return

        # Reveal one more word each time the timer passes word_delay
        if self.visible_words < len(self.words):
            self.timer += dt
            if self.timer >= self.word_delay:
                self.timer = 0.0
                self.visible_words += 1
                self.line_surfs = self._wrap_visible_words(self.box_rect.width - 20)

    def reveal_all(self):
        # Instant skip if the player clicks the letter box
        self.visible_words = len(self.words)
        self.line_surfs = self._wrap_visible_words(self.box_rect.width - 20)

    def _wrap_visible_words(self, max_width):
        lines = []
        current_line = ""
        # Only wrap the words revealed so far!
        for word in self.words[:self.visible_words]:
            test_line = current_line + word + " "
            if self.font.size(test_line)[0] <= max_width:
                current_line = test_line
            else:
                lines.append(current_line)
                current_line = word + " "
        lines.append(current_line)
        return [self.font.render(line, True, self.text_color) for line in lines]

    def draw(self, screen):
        self.envelope.draw(screen)
        if not self.envelope.is_open:
            return

        pygame.draw.rect(screen, (0, 0, 0), self.box_rect)  # Fill the box with black
        pygame.draw.rect(screen, (180, 180, 180), self.box_rect, 2)
        y_offset = self.box_rect.y + 10
        for surf in self.line_surfs:
            screen.blit(surf, (self.box_rect.x + 10, y_offset))
            y_offset += self.font.get_height() + 4