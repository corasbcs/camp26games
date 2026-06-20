import pgzrun
import random

WIDTH = 800
HEIGHT = 600

Score = 0
game_over = False
wship = Actor('powerupship.png')
def on_mouse_move(pos, rel, buttons):
    ship.x = pos[0]


ship = Actor('enemyblack4')
ship.x = 370
ship.y = 550

star = Actor('star_gold')
star.x = random.randint(20, 780)
star.y = 0

silver = Actor('star_silver')
silver.x = random.randint(20, 780)
silver.y = -600

bronze = Actor('star_bronze')
bronze.x = random.randint(20, 780)
bronze.y = -600




def update():
    global Score, game_over
    
    if keyboard.left:
        ship.x = ship.x - 5
    if keyboard.right:
        ship.x = ship.x + 5
    if keyboard.down:
        ship.y = ship.y + 5
    if keyboard.up:
        ship.y = ship.y - 5



    if ship.x < 0:
        ship.x = 799
    if ship.x > 800:
        ship.x = 1

    if ship.y < 0:
        ship.y = 599
    if ship.y > 600:
        ship.y = 1
    
    bronze.y += (0.4 + Score / 1000)
    star.y += (0.4 + Score / 5000)
    silver.y += (0.4 + Score / 10000)
    star.y += 4
    if star.y > 600:
        game_over = True
        star.x = random.randint(20, 780)
        star.y = 0
    if star.colliderect(ship):
        star.x = random.randint(20, 780)
        star.y = 0
        Score += 1

    silver.y += 4
    if silver.y > 600:
        game_over = True
        silver.x = random.randint(20, 780)
        silver.y = 0
    if silver.colliderect(ship):
        silver.x = random.randint(20, 780)
        silver.y = 0
        Score += 5


    bronze.y += 4
    if bronze.y > 600:
        game_over = True
        bronze.x = random.randint(20, 780)
        bronze.y = 0
    if bronze.colliderect(ship):
        bronze.x = random.randint(20, 780)
        bronze.y = -200
        Score += 25


    
        







def draw():
    screen.fill((80, 0, 250))
    if game_over == True:
        screen.draw.text('Game Over Loser, Better Luck Next Time', (175, 300), color = (255, 255, 255), fontsize = 40)
        screen.draw.text('Score: ' + str(Score), (360, 350), color = (255, 255, 255), fontsize = 40)
        
    else:
        star.draw()
        ship.draw()
        silver.draw()
        bronze.draw()
        screen.draw.text('Score: ' + str(Score), (15,10), color=(255,255,255), fontsize=30)

pgzrun.go()