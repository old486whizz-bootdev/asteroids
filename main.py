import sys
import pygame
from constants      import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, SHOT_RADIUS, PLAYER_SHOOT_SPEED
from logger         import log_state, log_event
from circleshape    import CircleShape
from player         import Player
from shot           import Shot
from asteroid       import Asteroid
from asteroidfield  import AsteroidField

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock  = pygame.time.Clock()
    dt     = 0.0
    updatable = pygame.sprite.Group()
    drawable  = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots     = pygame.sprite.Group()

    Player.containers        = (updatable, drawable)
    Shot.containers          = (shots, updatable, drawable)
    Asteroid.containers      = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)

    field     = AsteroidField()
    playerobj = Player((SCREEN_WIDTH / 2),(SCREEN_HEIGHT / 2))

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for item in asteroids:
            if item.collides_with(playerobj):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for projectile in shots:
                if item.collides_with(projectile):
                    log_event("asteroid_shot")
                    projectile.kill()
                    item.split()

        for item in drawable:
            item.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
