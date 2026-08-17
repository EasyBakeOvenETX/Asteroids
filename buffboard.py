import pygame
from constants import SCREEN_WIDTH

class Buffboard(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self):
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.font = pygame.font.Font(None, 36)
        self.color = "white"

        self.image = self.font.render(F"Testing Buffs", True, self.color)
        self.rect = self.image.get_rect(topright=(SCREEN_WIDTH // 1.1, 20))

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def update(self):
        self.image = self.font.render(F"Testing Buffs", True, self.color)
