import pgzrun
import random


WIDTH = 800
HEIGHT = 600


ship = Actor('playership1_red')
ship.x = 370
ship.y = 550

gem = Actor('laseryellowburst')
gem.x = random.randint(20, 780)
gem.y = 0

boom = Actor('meteorbrown_big3')
boom.x = random.randint(20, 780)
boom.y = 0

score = 0
game_over = False

def on_mouse_move(pos, rel, buttons):
        ship.x = pos[0]

def update():
    global score, game_over
    
    if keyboard.left:
        ship.x = ship.x - 5
    if keyboard.right:
        ship.x = ship.x + 5 
    
    gem.y += (4 + score / 5)
    if gem.y > 600:
        game_over = True

    if gem.colliderect(ship):
        gem.x = random.randint(20, 780)
        gem.y = 0 
        score += 1
    
    if boom.colliderect(ship):
        boom.x = random.randint(20, 780)
        boom.y = 0
    
    if boom.colliderect(ship):
        game_over = True



def draw():
    screen.fill((0, 0, 0))
    if game_over == True:
        screen.draw.text('Game Over', (300, 300),color=(255, 255, 255), fontsize=60)
        screen.draw.text('Score: ' + str(score), (330, 350), color=(255, 255, 255), fontsize=60)
    else:
        gem.draw()
        ship.draw()
        screen.draw.text('Score: ' + str(score), (15,10), color=(255, 255, 255),fontsize=30)
        #bomb_prob = .5
        bomb = random.randrange(0,1)
    #if boom > bomb_prob:
        boom.draw()



pgzrun.go() 