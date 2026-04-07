import pygame
import sys
from constants import *
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
from shot import Shot

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0


    x = SCREEN_WIDTH/2
    y = SCREEN_HEIGHT/2
    

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    field = AsteroidField()
    new_player = Player(x,y)



    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        
        screen.fill("black")
        updatable.update(dt)

        for objects in asteroids:
            if objects.collides_with(new_player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for each in shots:
                if each.collides_with(objects):
                    log_event("asteroid_shot")
                    each.kill()
                    objects.split()
            

        for thing in drawable:
            thing.draw(screen)
        
        pygame.display.flip()

        

        
        dt = clock.tick(60)/1000
        
        




if __name__ == "__main__":
    main()
