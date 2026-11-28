import pygame
from settings import WHITE, RED

class MidnightClock:
    def __init__(self, font, pos, start_hour=0, speed_minutes_per_sec=3.0):
        self.font = font
        self.pos = pos
        self.start_minutes = start_hour * 60
        self.current_minutes = float(self.start_minutes)
        self.end_minutes = 24 * 60  # 1440 minutes = 24:00 (Midnight)
        self.speed = speed_minutes_per_sec

    def update(self, dt):
        self.current_minutes += dt * self.speed
        # Return True when the clock strikes 24:00
        return self.current_minutes >= self.end_minutes

    def draw(self, screen):
        total = min(int(self.current_minutes), self.end_minutes)
        hours = total // 60
        minutes = total % 60
        time_str = f"{hours:02d}:{minutes:02d}"
        
        # Turn the clock red in the final 2 in-game hours (22:00 - 24:00) for tension!
        color = RED if hours >= 22 else WHITE
        surf = self.font.render(time_str, True, color)
        screen.blit(surf, self.pos)
