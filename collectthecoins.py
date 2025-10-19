import pgzrun
import random

WIDTH = 600
HEIGHT = 455
score=0
game_over=False
car = Actor("car2")
car.pos=50,300
coin = Actor("coin")
coin.pos=200,300

def draw():
    screen.blit("road",(0,0)) 
    car.draw()
    coin.draw()
    screen.draw.text("score:"+str(score),center=(300,10))
    if game_over:
        screen.fill("red")
        screen.draw.text("Game Over, Final Score:"+str(score),center=(300,10))
def randompos():
    coin.x=random.randint(0,600)
    coin.y=random.randint(0,455)

def time_up():
    global game_over
    game_over=True

def update():
    global score
    if keyboard.left:
        car.x-=5
    if keyboard.right:
        car.x+=5
    if keyboard.down:
        car.y-=5
    if keyboard.up:
        car.y+=5
    coin_collected=car.colliderect(coin)
    if coin_collected:
        randompos()
        score+=5
clock.schedule(time_up,60.0)

pgzrun.go()