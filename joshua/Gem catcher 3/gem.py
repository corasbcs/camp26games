import pgzrun
import random
WIDTH = 800
HEIGHT = 600


score = 0
game_over = False

rock = Actor ('meteorgrey_med2')
rock.x = random.randint(20, 780)
rock.y = 0

ship = Actor ('idle1')
ship.x = 370
ship.y = 550

def on_mouse_move(pos,rel,buttons):
    ship.x = pos[0]

gem = Actor ('mushroomred')
gem.x = random.randint(20, 780)
gem.y = 0

def update ():
    global score, game_over 
    if keyboard.left:
        ship.x = ship.x - 5
    if keyboard .right:
        ship.x = ship.x + 5
    if gem.y > 600:
        game_over = True
    if keyboard.left:
        ship.x -= 5
    if keyboard.right:
        ship.x += 5

    # Move gem (good)
    gem.y += (4 + score / 5)

    # Move rock (dangerous)
    rock.y += (4 + score / 5)

    # Collect gem
  #  if gem.colliderect(ship):
   #     score += 1
  #      gem.x = random.randint(20, 780)
  #      gem.y = 0

    # Rock kills you
    if rock.colliderect(ship):
        game_over = True

    # Respawn rock if missed
    if rock.y > 600:
        rock.x = random.randint(20, 780)
        rock.y = 0
    
    gem.y += 4
 
    gem.y += (4 + score / 5)
    if gem.colliderect(ship):
        gem.x = random.randint(20,780)
        gem.y = 0

        score += 1
def draw():
    screen.fill((80, 0, 70))
    if game_over == True:
        screen.draw.text('Game Over', (360,300), color=(255,255,255), fontsize=60)
        screen.draw.text('Score: ' +str(score), (360,350), color=(255,255,255), fontsize=60)
    else:
        screen.draw.text('Score: ' +str(score), (15,10), color =(255,255,255),fontsize=30)
        gem.draw()
        ship.draw()
        rock.draw()

pgzrun.go()         
