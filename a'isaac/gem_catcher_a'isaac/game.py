import pgzrun
import random

WIDTH = 800
HEIGHT = 600

score = 0
lives = 3  # Starting lives

ship = Actor('run6')
ship.x = 370
ship.y = 550

gem = Actor('powerupred_star')
gem.x = random.randint(20, 780)
game_over = False 

def on_mouse_move(pos,rel,buttons):
    ship.x = pos[0]

gem.y = 0
def update():
    global score, game_over, lives
    if keyboard. left:
        ship.x = ship.x - 5    
    if keyboard.right:
        ship.x = ship.x + 5   

    gem.y += (4 + score / 5)
    if gem.y > 600:
        lives-=1
        gem.x = random.randint(20, 780)
        gem.y = 0
        if lives == 0:           
            game_over = True
            gem.x = -1
            gem.y = -1

    if gem.colliderect(ship):
        gem.x = random.randint(20, 780)
        gem.y = 0
        score += 2
        score += 1
            
def draw():
    screen.fill((80, 0, 70))
    if game_over == True:
        screen.draw.text('score: ' + str(score), (15,10), color = (255,255,255),fontsize = 30)
        screen.draw.text('game_over', (360,300), color = (255,255,255),fontsize = 30)


    else:
        ship.draw()
        gem.draw()
        screen.draw.text('score: ' + str(score), (15,10), color = (255,255,255),fontsize = 30)
        screen.draw.text('lives: ' + str(lives), (15,30), color = (255,255,255),fontsize = 30)

pgzrun.go()