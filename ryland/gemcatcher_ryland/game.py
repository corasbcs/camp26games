import pgzrun
import random

WIDTH = 800
HEIGHT = 600

score = 0
game_over = False

ship = Actor('p1_front')
ship.x = 370
ship.y = 550

gem = Actor('star')
gem.x = random.randint(20, 780)
gem.y = 0

def update():
    global score, game_over

    if keyboard.left:
        ship.x = ship.x - 5
    if keyboard.right:
        ship.x = ship.x + 5
    
    gem.y = gem.y + 4
    if gem.y > 600:
        game_over = True
       
    if gem.colliderect(ship):
        gem.x = random.randint(20,780)
        gem.y = 0
        score += 1


def draw():
    screen.fill((20, 80, 70))
    if game_over == True:
        screen.draw.text('Game Over', (360, 300), color=(255,255,255), fontsize=60)
        screen.draw.text('Score: ' + str(score), (360,350), color=(255,255,255), fontsize=60)
    
    gem.draw()
    ship.draw()
    screen.draw.text('Score: ' + str(score), (15, 10), color=(255, 255, 255), fontsize=30)
    
pgzrun.go()