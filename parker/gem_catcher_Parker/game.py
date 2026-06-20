import pgzrun
import random


WIDTH = 800 
HEIGHT = 600 

score = 0
lives = 3
game_over = False 


def on_mouse_move(pos, rel, buttons):
    ship.x = pos [0] 

ship = Actor('playership1_red')
ship.x = 370
ship.y = 550


gem = Actor('coingold') 
gem.x = random.randint(20, 780)
gem.y = 0 


def update(): 
    global score, game_over, lives

    if keyboard.left:
        ship.x = ship.x - 5
    if keyboard.right: 
         ship.x = ship.x + 5 

    
    gem.y += (4 + score / 5)
    if gem.y > 600: 
     lives -= 1
    if gem.y > 600:
     gem.x = random.randint(20, 780)
     gem.y = 0   
    if lives == 0:
      game_over = True 
    while game_over == True: return gem.draw() 
    while game_over == True: return ship.draw()   

    if gem.colliderect(ship):
       gem.x = random.randint(20, 780) 
       gem.y = 0
       score += 1 

      
def draw():
    screen.fill((80, 0, 235))  
    if game_over == True: 
        screen.draw.text('Game Over', (360, 300), color=(255,255,255), fontsize=60)
        screen.draw.text('score: ' + str(score), (360, 350), color=(255,255,255), fontsize=60)
    else:
       gem.draw()
       ship.draw() 
       screen.draw.text('Score: ' + str(score), (15,10), color=(255,255,255), fontsize=30)
       screen.draw.text('Lives: ' + str(lives), (15,50), color=(255,0,0), fontsize=30)
       
     

pgzrun.go() 