import tkinter as tk
import random, math, time

WINDOW_W, WINDOW_H = 900, 700
WORLD_W, WORLD_H = 2000, 1400
FPS = 30

NPC_COUNT = 6
PICKUP_COUNT = 12
POLICE_COUNT = 2

def clamp(v,a,b): return max(a,min(b,v))

# ------------------------

class GameObject:
    def __init__(self,x,y,w,h,color):
        self.x=x
        self.y=y
        self.w=w
        self.h=h
        self.color=color

    def bbox(self):
        return (self.x-self.w/2,self.y-self.h/2,self.x+self.w/2,self.y+self.h/2)

    def intersects(self,o):
        ax1,ay1,ax2,ay2=self.bbox()
        bx1,by1,bx2,by2=o.bbox()
        return not (ax2<bx1 or ax1>bx2 or ay2<by1 or ay1>by2)

# ------------------------
# PLAYER
# ------------------------

class Person(GameObject):

    def __init__(self,x,y):

        super().__init__(x,y,16,16,"yellow")

        self.base_speed=3
        self.speed=3
        self.in_car=None

    def update(self,keys):

        if self.in_car:
            return

        if "shift_l" in keys or "shift_r" in keys:
            self.speed=5
        else:
            self.speed=3

        dx=0
        dy=0

        if "w" in keys or "up" in keys: dy-=self.speed
        if "s" in keys or "down" in keys: dy+=self.speed
        if "a" in keys or "left" in keys: dx-=self.speed
        if "d" in keys or "right" in keys: dx+=self.speed

        self.x+=dx
        self.y+=dy

        self.x=clamp(self.x,0,WORLD_W)
        self.y=clamp(self.y,0,WORLD_H)

# ------------------------
# CAR
# ------------------------

class Car(GameObject):

    def __init__(self,x,y,color="red"):

        super().__init__(x,y,34,18,color)

        self.angle=0
        self.speed=random.uniform(1,2)
        self.driver=None

    def update(self):

        self.x+=math.cos(self.angle)*self.speed
        self.y+=math.sin(self.angle)*self.speed

# ------------------------
# BULLET
# ------------------------

class Bullet(GameObject):

    def __init__(self,x,y,dx,dy):

        super().__init__(x,y,4,4,"white")

        self.dx=dx
        self.dy=dy

    def update(self):

        self.x+=self.dx
        self.y+=self.dy

# ------------------------
# WORLD
# ------------------------

class World:

    def __init__(self):

        self.buildings=[]
        self.cars=[]
        self.police=[]
        self.pickups=[]

        self.generate()

    def generate(self):

        for _ in range(25):

            x=random.randint(100,WORLD_W-100)
            y=random.randint(100,WORLD_H-100)

            w=random.randint(80,160)
            h=random.randint(80,160)

            self.buildings.append(GameObject(x,y,w,h,"#333"))

        for _ in range(NPC_COUNT):

            x=random.randint(100,WORLD_W-100)
            y=random.randint(100,WORLD_H-100)

            car=Car(x,y,random.choice(["red","orange","cyan"]))
            self.cars.append(car)

        for _ in range(POLICE_COUNT):

            x=random.randint(100,WORLD_W-100)
            y=random.randint(100,WORLD_H-100)

            car=Car(x,y,"blue")
            self.police.append(car)

        for _ in range(PICKUP_COUNT):

            x=random.randint(50,WORLD_W-50)
            y=random.randint(50,WORLD_H-50)

            self.pickups.append(GameObject(x,y,12,12,"gold"))

# ------------------------
# GAME
# ------------------------

class Game:

    def __init__(self,root):

        self.root=root
        self.canvas=tk.Canvas(root,width=WINDOW_W,height=WINDOW_H,bg="#111")
        self.canvas.pack()

        self.world=World()

        self.player=Person(500,500)

        self.keys=set()

        self.bullets=[]

        self.score=0

        root.bind("<KeyPress>",self.keydown)
        root.bind("<KeyRelease>",self.keyup)

        self.loop()

    def keydown(self,e):

        self.keys.add(e.keysym.lower())

        if e.keysym=="space":

            mx=random.uniform(-6,6)
            my=random.uniform(-6,6)

            self.bullets.append(Bullet(self.player.x,self.player.y,mx,my))

        if e.keysym.lower()=="e":

            for car in self.world.cars:

                if self.player.intersects(car):

                    self.player.in_car=car
                    car.driver=self.player

    def keyup(self,e):
        self.keys.discard(e.keysym.lower())

    # ------------------------

    def update(self):

        self.player.update(self.keys)

        for car in self.world.cars:

            if car.driver==self.player:

                if "w" in self.keys:
                    car.speed=4
                if "s" in self.keys:
                    car.speed=-3

                if "a" in self.keys:
                    car.angle-=0.1
                if "d" in self.keys:
                    car.angle+=0.1

                car.update()

                self.player.x=car.x
                self.player.y=car.y

            else:

                car.update()

        for police in self.world.police:

            dx=self.player.x-police.x
            dy=self.player.y-police.y

            police.angle=math.atan2(dy,dx)
            police.speed=3

            police.update()

            if police.intersects(self.player):

                self.score=max(0,self.score-50)

        for b in self.bullets:

            b.update()

        self.bullets=[b for b in self.bullets if 0<b.x<WORLD_W and 0<b.y<WORLD_H]

        remaining=[]

        for p in self.world.pickups:

            if self.player.intersects(p):
                self.score+=50
            else:
                remaining.append(p)

        self.world.pickups=remaining

    # ------------------------

    def draw(self):

        c=self.canvas
        c.delete("all")

        camx=self.player.x-WINDOW_W/2
        camy=self.player.y-WINDOW_H/2

        def w2s(x,y):
            return x-camx,y-camy

        for b in self.world.buildings:

            x1,y1=w2s(b.x-b.w/2,b.y-b.h/2)
            x2,y2=w2s(b.x+b.w/2,b.y+b.h/2)

            c.create_rectangle(x1,y1,x2,y2,fill=b.color)

        for p in self.world.pickups:

            sx,sy=w2s(p.x,p.y)
            c.create_oval(sx-6,sy-6,sx+6,sy+6,fill="gold")

        for car in self.world.cars+self.world.police:

            sx,sy=w2s(car.x,car.y)

            c.create_rectangle(sx-15,sy-8,sx+15,sy+8,fill=car.color)

        for b in self.bullets:

            sx,sy=w2s(b.x,b.y)
            c.create_oval(sx-2,sy-2,sx+2,sy+2,fill="white")

        sx,sy=w2s(self.player.x,self.player.y)

        if not self.player.in_car:

            c.create_oval(sx-8,sy-8,sx+8,sy+8,fill="yellow")

        c.create_text(10,10,anchor="nw",fill="white",text=f"Score: {self.score}")

        # minimap

        scale=0.1
        mx=WINDOW_W-210
        my=10

        c.create_rectangle(mx,my,mx+200,my+140,outline="white")

        px=mx+self.player.x*scale
        py=my+self.player.y*scale

        c.create_oval(px-3,py-3,px+3,py+3,fill="yellow")

    # ------------------------

    def loop(self):

        self.update()
        self.draw()

        self.root.after(int(1000/FPS),self.loop)

# ------------------------

root=tk.Tk()
root.title("Mini GTA Python")

Game(root)

root.mainloop()