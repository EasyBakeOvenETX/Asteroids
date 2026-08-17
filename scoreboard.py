import pygame
from constants import SCREEN_WIDTH

class Scoreboard(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self):
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.score = 0
        self.font = pygame.font.Font(None, 36)
        self.color = "white"

        self.image = self.font.render(F"Score: {self.score}", True, self.color)
        self.rect = self.image.get_rect(midtop=(SCREEN_WIDTH //2, 10))

    def update(self):
        self.image = self.font.render(F"Score: {self.score}", True, self.color)

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def tick_score(self):
        self.score += 1
        self.image = self.font.render(F"Score: {self.score}", True, self.color)
