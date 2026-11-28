import pygame
from random import choice

PART_CLUES = {
    "head": {
        "Elf Hat": ["a pointy green hat with a bell", "a jingling workshop cap"],
        "Santa": ["a jolly white beard", "a fluffy snowy beard"],
        "Snowman": ["a frosty head with a carrot nose", "a chilly face made of snow"],
        "Reindeer": ["cute antlers on top", "a shiny red nose and antlers"]
    },
    "torso": {
        "Green Coat": ["a cozy green tunic", "an elf's workshop jacket"],
        "Red Suit": ["a bright red sleigh coat", "a warm crimson suit"],
        "Ugly Sweater": ["a silly knitted holiday sweater", "a festive pattern sweater"],
        "Armor": ["shiny knight armor", "a brave metal chestplate"]
    },
    "arms": {
        "Mittens": ["warm fuzzy mittens", "cozy winter mittens"],
        "Candy Cane": ["a sweet striped treat in hand", "a peppermint cane"],
        "Wood Arms": ["twigs for arms", "branches from a winter tree"],
        "Gloves": ["fancy winter gloves", "neat button-up gloves"]
    },
    "legs": {
        "Elf Boots": ["curled-toe workshop shoes", "pointy green boots"],
        "Black Boots": ["heavy boots for deep snow", "sturdy black winter boots"],
        "Carrot Legs": ["crunchy orange legs", "two bright carrots to walk on"],
        "Hooves": ["clattering hooves for rooftops", "reindeer hooves"]
    }
}

class Letter:
    def __init__(self, font, box_rect, text_color=(255, 255, 255), word_delay=0.08):
        self.box_rect = box_rect
        self.font = font
        self.text_color = text_color
        self.word_delay = word_delay  # Seconds between each word
        self.timer = 0.0
        
        # 1. Pick random target parts & clues
        self.wish = {cat: choice(list(options.keys())) for cat, options in PART_CLUES.items()}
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
        pygame.draw.rect(screen, (180, 180, 180), self.box_rect, 2)
        y_offset = self.box_rect.y + 10
        for surf in self.line_surfs:
            screen.blit(surf, (self.box_rect.x + 10, y_offset))
            y_offset += self.font.get_height() + 4


WHITE = (255, 255, 255)

def show_letter(screen, letter):
    
    screen.fill((0, 0, 0))  # Clear the screen with black
    letter.draw(screen)     # Draw the letter
    pygame.display.flip()   # Update the display
    
def _gameplay_(screen, bg, font, score, letter, delta_time):
    screen.blit(bg, (0, 0))
    screen.blit(font.render(f"Score: {score}", True, WHITE), (300, 10))
    letter_box = pygame.Rect(50, 100, 540, 200)
    letter.update(delta_time)
    letter.draw(screen)
    
    
    
