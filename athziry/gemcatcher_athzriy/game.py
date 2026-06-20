import pgzrun
import random 

WIDTH = 800
HEIGHT = 600

lives = 3
score = 0
game_over = False

def on_mouse_move(pos, rel, buttons):
    ship.x = pos[0]


ship = Actor('dead8')
ship.x = 370
ship.y = 550 

gem = Actor('snakelava_ani')
gem.x = random.randint(20,780)
gem.y = 0

def update(): 
    global score, game_over 
    global lives, game_over
   
    if keyboard.left:
        ship.x = ship.x - 5
    if keyboard.right:
        ship.x = ship.x + 5
   
    gem.y += (4 + score / 5)
    if gem.y > 600: 
        lives -= 1
        gem.x = random.randint(20,780)
        gem.y = 0

    if lives == 0:
        game_over = True   

    if gem.colliderect(ship):
        score += 1
        gem.x = random.randint(20, 780)
        gem.y = 0

    if game_over == True:
        gem.x = 0
        gem.y = 0

def draw():
    screen.fill((80, 9, 47)) 
    if game_over == True:    
        screen.draw.text('Game Over', (360, 300), color=(255,255,255), fontsize=60)
        screen.draw.text('Score:' + str(score), (360, 350), color=(255,255,255), fontsize=60)
    else:
        gem.draw()
        ship.draw()
        screen.draw.text('Score: ' + str(score), (15,10), color=(255,255,255), fontsize=30)
        screen.draw.text('Lives: ' + str(lives), (15,30), color=(255,255,255), fontsize=30)


pgzrun.go()