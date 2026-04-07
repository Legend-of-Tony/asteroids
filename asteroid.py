import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y , radius):
        super().__init__(x,y,radius)
    
    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        new_angle = random.uniform(20,50)
        baby1_velocity = self.velocity.rotate(new_angle)
        baby2_velocity = self.velocity.rotate(-new_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        baby1 = Asteroid(self.position.x, self.position.y, new_radius)
        baby1.velocity = baby1_velocity * 1.2
        baby2 = Asteroid(self.position.x, self.position.y, new_radius)
        baby2.velocity = baby2_velocity * 1.2
