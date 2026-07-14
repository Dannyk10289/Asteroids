import pygame
from pygame.transform import rotate
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS
from constants import ASTEROID_MAX_RADIUS
from circleshape import CircleShape
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)


    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            random_angle = random.uniform(20, 50)
            log_event("asteroid_split")
            velocity_one = self.velocity.rotate(random_angle) * 1.2
            velocity_two = self.velocity.rotate(-random_angle) * 1.2
            new_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid_one = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
            new_asteroid_two = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
            new_asteroid_one.velocity = velocity_one
            new_asteroid_two.velocity = velocity_two


