import pgzrun
import random

WIDTH = 1000
HEIGHT = 600

score = 0 #score i think, also this is a comment
game_over = False
lives = 3

background = images.bckground

ship = Actor('playership1_blue')
ship.x = 370
ship.y = 550

gem = Actor('gemred')
gem.x = random.randint(20, 780)
gem.y = 0

def update():
    global score, game_over, lives
            
    if keyboard.A or keyboard.left:
        ship.x -= 8
    if keyboard.D or keyboard.right:
        ship.x += 8
    if gem.colliderect(ship):
        gem.x = random.randint(20, 780)
        gem.y = 0
        score += 1 #i did this before they said to add it lol


    gem.y += (3 + score / 5)
    if gem.y > 600:
        lives = lives - 1
        if lives == 0:
            game_over = True
    if gem.y > 600:
        gem.x = random.randint(20, 780)
        gem.y = 0
        

def draw():
    screen.blit(background, (0, 0))


    if game_over == True:
        screen.draw.text('Game Over, eggman.', (360, 300), color=(255,255,255), fontsize=60)
        screen.draw.text('Score ' + str(score), (360, 350), color=(255,255,255), fontsize=35)

    else:
        ship.draw()
        gem.draw()
        screen.draw.text('Score: ' + str(score), (15,10), color=(255,255,255), fontsize=45)
        if lives == 3:
            screen.draw.text('Lives: ' + str(lives), (15,50), color=(255,255,255), fontsize=45)
        if lives == 2: 
            screen.draw.text('Lives: ' + str(lives), (15,50), color=(255,255,0), fontsize=45)
        if lives == 1: 
            screen.draw.text('Lives: ' + str(lives), (15,50), color=(255,0,0), fontsize=45)

pgzrun.go()