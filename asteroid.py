import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS
# If CircleShape doesn't set velocity by default, we'll defensively set it.

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float):
        super().__init__(x, y, radius)
        if not hasattr(self, "velocity"):
            self.velocity = pygame.Vector2(0, 0)
        # auto-add to groups defined on the class
        self.add(*Asteroid.containers)

    def update(self, dt: float):
        # straight-line motion
        self.position += self.velocity * dt

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        angle = random.uniform(20, 50)
        v1 = self.velocity.rotate(+angle) * 1.2
        v2 = self.velocity.rotate(-angle) * 1.2
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        a = Asteroid(self.position.x, self.position.y, new_radius)
        b = Asteroid(self.position.x, self.position.y, new_radius)
        a.velocity = v1
        b.velocity = v2
