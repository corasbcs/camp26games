import pgzrun
import random

WIDTH = 800
HEIGHT = 600

score = 0
game_over = False

def on_mouse_move(pos, rel, buttons):
    ship.x = pos[0]

gem = Actor('gemblue')
gem.x = random.randint(20, 788)
gem.y = 0

ship = Actor('playership1_blue')
ship.x = 370
ship.y = 550

def update():
    global score
    global game_over

    if keyboard.a:
        ship.x = ship.x - 5
    if keyboard.d:
        ship.x = ship.x +5

    gem.y += (4 + score / 5)
    if gem.y > 600:
        game_over = True

    if gem.colliderect(ship):
        gem.x = random.randint(20, 780)
        gem.y = 0
        score += 1

def draw():
    screen.fill ((80, 0, 70))
    if game_over == True:
        screen.draw.text('Game Over', (360, 300), color=(255,255,255), fontsize=60)

    else:
        ship.draw()
        gem.draw()
        screen.draw.text('Score: ' + str(score), (15,10), color=(255,255,255), fontsize=30)

pgzrun.go()