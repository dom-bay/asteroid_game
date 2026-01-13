import pygame
from circleshape import CircleShape
from constants import *

class Shot(CircleShape):
    def __init__(self, x, y, direction_vector):
        super().__init__(x, y, SHOT_RADIUS)
        self.velocity = direction_vector 

    def draw(self, surface):
        pygame.draw.circle(
            surface,
            "white",
            (int(self.position.x), int(self.position.y)),
            self.radius,
            LINE_WIDTH
        )
    
    def update(self, dt):
        self.position += self.velocity * dt