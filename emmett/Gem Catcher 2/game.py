import pgzrun
import random
WIDTH=800
HEIGHT=600


score=0
game_over = False
ship = Actor('idle1.png')
ship.x=370
ship.y=550


gem=Actor('gemred.png')
gem.x=random.randint(20, 780)
gem.y=0

bee=Actor('bee_fly.png')
bee.x=0
bee.y=random.randint(5, 570)

boss=Actor('flyfly1.png')
boss.x=200
boss.y=200

loser=Actor('dead8.png')
loser.x=200
loser.y=200

meteor=Actor('meteorbrown_big2.png')
meteor.x=random.randint(1,800)
meteor.y=-100

meteorb=Actor('meteorbrown_small1.png')
meteorb.x=-200
meteorb.y=random.randint(1,600)

def update():
    global score, game_over

    if ship.colliderect(meteor):
        game_over=True
    if ship.colliderect(meteorb):
        game_over=True
    if meteor.y>600:
        meteor.y=-100
        meteorb.x=random.randint(1,800)
    if meteorb.x>800:
        meteorb.y=random.randint(1,600)
        meteorb.x=-200
    if score>6:
        meteor.y+=6
        meteorb.x+=9
    if ship.x>0:
        if keyboard.left:
            ship.x=ship.x-5
    if ship.x<800:
        if keyboard.right:
            ship.x=ship.x+5
    if ship.y>0:
        if keyboard.up:
            ship.y=ship.y-5
    if ship.y<600:
        if keyboard.down:
            ship.y=ship.y+5
    bee.x+=3
    if bee.x>800:
        bee.x=0
        bee.y=random.randint(5,570)
    gem.y+=4
    if gem.y>600:
        gem.x=random.randint(20, 780)
        gem.y=0
    if gem.colliderect(ship):
        gem.x=random.randint(20,780)
        gem.y=0
        score+=1
    if gem.y>558:
        game_over=True
    if ship.colliderect(bee):
        game_over=True
        
def draw():
    screen.fill((204, 52, 51))
    if game_over==True:
        screen.draw.text('Game Over Bum', (360, 360), color=(255, 255, 255), fontsize=60)
        screen.draw.text('Score: ' + str(score), (360, 500), color=(255, 100, 255), fontsize=60)
        loser.draw()
    else:
        gem.draw()
        ship.draw()
        bee.draw()
        screen.draw.text('Score ' + str(score), (15, 10), color=(255, 255, 255), fontsize=30)
        if score>5 and score<20:
            boss.draw()
            meteor.draw()
            meteorb.draw()
            if score<7:
                screen.draw.text('Boss Battle!', (400,30), color=(255, 255, 255), fontsize=60)
pgzrun.go() 