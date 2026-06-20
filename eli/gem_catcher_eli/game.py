import pgzrun
import random



WIDTH = 800
HEIGHT = 600
ship = Actor('playership1_blue')
ship.x = 30
ship.y = 550

gem = Actor('gemblue')
gem.x = random.randint(28, 700)
gem.y = 0


score=0


game_over= False

def on_mouse_move(pos,rel, buttons):
   ship.x = pos[0]
   ship.y = pos[1]

def update():
   global score
   global game_over
   
   if gem.y > 600:
      game_over = True



   if keyboard.left:
      ship.x = ship.x - 5
   if keyboard.right:
      ship.x = ship.x + 5
   if keyboard.up:
      ship.y = ship.y - 5
   if keyboard.down:
      ship.y = ship.y + 5


   gem.y += (0.1 + score / 5)
   if gem.y > 600:
      game_over = True

   if gem.colliderect(ship):
      gem.x = random.randint(20, 700)
      gem.y = 0
      score=score+1


def draw():
   screen.fill((80, 0, 70))
   if game_over == True:
      screen.draw.text('score = '+ str(score), (15,40),color=(255,255,255),fontsize = 30)
      screen.draw.text('GAME OVER', (15,10),color=(255,255,255),fontsize = 30)
   else:
      gem.draw()
      ship.draw()
      screen.draw.text('score = '+ str(score), (15,10),color=(255,255,255),fontsize = 30)

pgzrun.go()