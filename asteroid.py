import circleshape
import pygame
import logger
import random
from constants import *

class Asteroid(circleshape.CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        logger.log_event("asteroid_split")
        angle = random.uniform(20, 50)
        asteroid_1_angle = self.velocity.rotate(angle)
        asteroid_2_angle = self.velocity.rotate(angle * (-1))
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_1.velocity = asteroid_1_angle * 1.2
        asteroid_2.velocity = asteroid_2_angle * 1.2
