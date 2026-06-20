from operator import ge

import pgzrun
import random

background = images.back

WIDTH = 800
HEIGHT = 600

score = 0
game_over = False

lives = 5

shield = Actor('shieldgold.png')
shield.x = 82
shield.y = 50

ship = Actor('tank_sand.png')
ship.x = 370
ship.y = 550

ship2 = Actor('tank_red.png')
ship2.x = 0
ship2.y = random.randint(20,580)

ship3 = Actor('tank_blue.png')
ship3.x = 0
ship3.y = random.randint(20,580)

ship4 = Actor('tank_green.png')
ship4.x = 800
ship4.y = random.randint(20,580)

ship5 = Actor('tank_dark.png')
ship5.x = 800
ship5.y = random.randint(20,580)

gem = Actor('coinsilver.png')
gem.x = random.randint(20,780)
gem.y = 0

gem2 = Actor('coingold.png')
gem2.x = random.randint(20,780)
gem2.y = 0

gem3 = Actor('coinbronze.png')
gem3.x = random.randint(20,780)
gem3.y = 0

gem4 = Actor('bomb.png')
gem4.x = random.randint(420,780)
gem4.y = 0

gem5 = Actor('bomb.png')
gem5.x = random.randint(20,380)
gem5.y = 0

gem6 = Actor('gemblue.png')
gem6.x = random.randint(20,780)
gem6.y = -11

gem7 = Actor('gemblue.png')
gem7.x = random.randint(20,780)
gem7.y = -11

gem8 = Actor('gemblue.png')
gem8.x = random.randint(20,780)
gem8.y = -11

def update():
    global score, game_over, lives

    if keyboard.r:
        if game_over == True:
            score = 0
            game_over = False
            ship.x = 370
            ship.y = 550
            ship2.x = 0
            ship2.y = random.randint(20,580)
            ship3.x = 0
            ship3.y = random.randint(20,580)
            ship4.x = 800
            ship4.y = random.randint(20,580)
            ship5.x = 800
            ship5.y = random.randint(20,580)
            gem.x = random.randint(20,780)
            gem.y = 0
            gem2.x = random.randint(20,780)
            gem2.y = 0
            gem3.x = random.randint(20,780)
            gem3.y = 0
            gem4.x = random.randint(420,780)
            gem4.y = 0
            gem5.x = random.randint(20,380)
            gem5.y = 0
            lives = 5
            gem6.x = random.randint(20,780)
            gem6.y = -11
            gem7.x = random.randint(20,780)
            gem7.y = -11
            gem8.x = random.randint(20,780)
            gem8.y = -11

    if keyboard.a:
        ship.x = ship.x - (5 + score / 25)
    if keyboard.d:
        ship.x = ship.x + (5 + score / 25)
    if keyboard.s  :
        ship.y = ship.y + (5 + score / 25)
    if keyboard.w:
        ship.y = ship.y - (5 + score / 25) 

    if ship.x < 0:
        ship.x =  799
    if ship.x > 800:
        ship.x =  1

    if ship.y < 0:
        ship.y = 599
    if ship.y > 600:
        ship.y =  1

    ship2.x += 3
    if ship2.x > 800:
        ship2.y = random.randint(20,580)
        ship2.x = 0

    if ship2.colliderect(ship):
        game_over = True

    ship3.x += 4
    if ship3.x > 800:
        ship3.y = random.randint(20,580)
        ship3.x = 0

    if ship3.colliderect(ship):
        game_over = True

    ship4.x -= 3
    if ship4.x < 0:
        ship4.y = random.randint(20,580)
        ship4.x = 800

    if ship4.colliderect(ship):
        game_over = True

    ship5.x -= 4
    if ship5.x < 0:
        ship5.y = random.randint(20,580)
        ship5.x = 800

    if ship5.colliderect(ship):
        game_over = True

    gem.y += 1.33
    if gem.y > 600:
        gem.x = random.randint(20,780)
        gem.y = 0
        lives -= 1

    if gem.colliderect(ship):
        gem.x = random.randint(20,780)
        gem.y = 0
        score += 2

    gem2.y += 2
    if gem2.y > 600:
        gem2.x = random.randint(20,780)
        gem2.y = 0
        lives -= 1

    if gem2.colliderect(ship):
        gem2.x = random.randint(20,780)
        gem2.y = 0
        score += 3

    gem3.y += 0.66
    if gem3.y > 600:
        gem3.x = random.randint(20,780)
        gem3.y = 0
        lives -= 1

    if gem3.colliderect(ship):
        gem3.x = random.randint(20,780)
        gem3.y = 0
        score += 1

    gem4.y += (2 + score / 20)
    if gem4.y > 600:
        gem4.x = random.randint(20,780)
        gem4.y = 0

    if gem4.colliderect(ship):
        gem4.x = random.randint(420,780)
        gem4.y = 0
        score -= 5
        lives -= 1

    gem5.y += (2 + score / 20)
    if gem5.y > 600:
        gem5.x = random.randint(20,380)
        gem5.y = 0

    if gem5.colliderect(ship):
        gem5.x = random.randint(20,380)
        gem5.y = 0
        score -= 5
        lives -= 1

    if lives == 1:
        gem6.y += 5
        gem7.y += 5
        gem8.y += 5
    else:
        gem6.y =-11
        gem7.y =-11
        gem8.y =-11

    if gem6.colliderect(ship):
        lives += 1

    if gem7.colliderect(ship):
        lives += 1

    if gem8.colliderect(ship):
        lives += 1
            
    if lives <= 0:
        game_over = True

def draw():
    screen.blit(background, (0, 0))
    if game_over == True:
        screen.draw.text('Game Over', (300,270), color=(255,255,255), fontsize=60)
        screen.draw.text('Score: ' + str(score), (300, 310), color=(255,255,255), fontsize=60)
        screen.draw.text('Press R to restart', (300, 350), color=(255,255,255), fontsize=60)
    else:
        ship.draw()
        ship2.draw()
        ship3.draw()
        ship4.draw()
        ship5.draw()
        gem.draw()
        gem2.draw()
        gem3.draw()
        gem4.draw()
        gem5.draw()
        gem6.draw()
        gem7.draw()
        gem8.draw()
        shield.draw()
        screen.draw.text(f"Score: {score}", (10, 10),color=(0,0,0),fontsize=30)
        screen.draw.text(f"Lives: {lives}", (10, 40),color=(0,0,0),fontsize=30)

pgzrun.go() # Must be last line 