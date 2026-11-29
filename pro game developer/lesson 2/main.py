import pygame
pygame.init()

WIDTH=800
HEIGHT=600

screen = pygame.display.set_mode((WIDTH,HEIGHT))

screen.fill("blue")

class Rectangle():
    def __init__(self,colour,dim):
        self.colour=colour
        self.dim=dim
        self.screen=screen
    def drect(self):
        self.rectd=pygame.draw.rect(self.screen,self.colour,self.dim)
greenRect=Rectangle("green",(50,20,100,120))
greenRect.drect()

redRect=Rectangle("red",(130,350,250,240))
redRect.drect()

pinkRect=Rectangle("pink",(470,400,242,120))
pinkRect.drect()

orangeRect=Rectangle("orange",(200,200,500,500))
orangeRect.drect()

tealRect=Rectangle("teal",(200,0,300,200))
tealRect.drect()

while True:
    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

