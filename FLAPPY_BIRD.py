from pgzero.builtins import Actor, keyboard
import random
WIDTH=400
HEIGHT=708
BIRD=Actor('bird1')
BIRD.pos=100,350
GRAVITY=0.25
BIRD_SPEED=0
PIPE_SPEED=2
PIPE_GAP=150
pipes=[]
def draw():
    screen.clear()
    screen.blit('background',(0,0))
    BIRD.draw()
    for pipe in pipes:
        pipe.draw()
def update():
    global BIRD_SPEED
    BIRD_SPEED+=GRAVITY
    BIRD.y+=BIRD_SPEED
    if keyboard.space:
        BIRD_SPEED=-5
    if random.randint(1,100)<2:
        pipe_height=random.randint(100,400)
        pipes.append(Actor('pipe',(WIDTH,pipe_height)))
        pipes.append(Actor('pipe',(WIDTH,pipe_height+PIPE_GAP)))
    for pipe in pipes:
        pipe.x-=PIPE_SPEED
    pipes[:] = [pipe for pipe in pipes if pipe.x > -50]
    for pipe in pipes:
        if BIRD.colliderect(pipe):
            print("Game Over")
            exit()