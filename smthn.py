import turtle
import random
import math

# ------------------------------------------------------------
# CONFIG
# ------------------------------------------------------------
WIDTH, HEIGHT = 28, 31
TILE = 16
GHOST_NORMAL_SPEED = 0.3
GHOST_FRIGHT_SPEED = 0.1
FRIGHT_DURATION = 200  # frames (~20 seconds at 120ms per frame)

# Tile meanings: 0=empty, 1=wall, 2=dot, 3=power pellet

# ------------------------------------------------------------
# SETUP SCREEN
# ------------------------------------------------------------
wn = turtle.Screen()
wn.setup(WIDTH*TILE+40, HEIGHT*TILE+40)
wn.bgcolor("black")
wn.tracer(False)

drawer = turtle.Turtle()
drawer.hideturtle()
drawer.penup()
drawer.speed(0)

# ------------------------------------------------------------
# MAP
# ------------------------------------------------------------
board = []

def create_map():
    global board
    board = []
    for r in range(HEIGHT):
        row = []
        for c in range(WIDTH):
            if r == 0 or r == HEIGHT-1 or c == 0 or c == WIDTH-1:
                row.append(1)
            else:
                row.append(2)
        board.append(row)

    # Outer walls and corridors
    for r in range(3, HEIGHT-3):
        board[r][1] = board[r][26] = 1
    for c in range(3,25):
        board[3][c] = board[27][c] = 1

    # Middle rectangular walls
    for r in range(7,11):
        for c in range(6,22):
            if (r==7 or r==10) or (c==6 or c==21):
                board[r][c] = 1

    # Inside left/right walls
    for r in range(14,18):
        for c in [3,24]:
            board[r][c] = 1

    # Additional obstacles
    extra_walls = [(9,9),(9,18),(17,9),(17,18),(11,12),(11,15),(15,12),(15,15),
                   (5,5),(5,22),(23,5),(23,22),(13,7),(14,7),(13,23),(14,23)]
    for r,c in extra_walls:
        board[r][c] = 1

    # Power pellets
    pellets = [(1,3),(26,3),(1,27),(26,27)]
    for px,py in pellets:
        board[py][px] = 3

create_map()

# ------------------------------------------------------------
# ENTITIES
# ------------------------------------------------------------
pac = {"x":14, "y":23, "dx":0, "dy":0, "powered":0}

ghosts = [
    {"x":13, "y":14, "dx":1, "dy":0, "color":"red", "fright":False, "fright_timer":0, "eaten":False, "home_x":14, "home_y":14, "speed":GHOST_NORMAL_SPEED},
    {"x":15, "y":14, "dx":-1, "dy":0, "color":"cyan", "fright":False, "fright_timer":0, "eaten":False, "home_x":14, "home_y":14, "speed":GHOST_NORMAL_SPEED},
    {"x":14, "y":14, "dx":0, "dy":1, "color":"pink", "fright":False, "fright_timer":0, "eaten":False, "home_x":14, "home_y":14, "speed":GHOST_NORMAL_SPEED},
    {"x":14, "y":16, "dx":0, "dy":-1, "color":"orange", "fright":False, "fright_timer":0, "eaten":False, "home_x":14, "home_y":14, "speed":GHOST_NORMAL_SPEED}
]

score = 0

# ------------------------------------------------------------
# DRAWING FUNCTIONS
# ------------------------------------------------------------

def draw():
    drawer.clear()
    for r in range(HEIGHT):
        for c in range(WIDTH):
            tile = board[r][c]
            x = c*TILE - WIDTH*TILE/2
            y = HEIGHT*TILE/2 - r*TILE
            if tile == 1:
                draw_square(x,y, "#2233aa")
            elif tile == 2:
                draw_dot(x+TILE/2, y-TILE/2, 4, "white")
            elif tile == 3:
                draw_dot(x+TILE/2, y-TILE/2, 10, "orange")

    draw_pacman()
    for g in ghosts:
        draw_ghost(g)

    wn.title(f"Pac-Man — Score: {score}")
    wn.update()


def draw_square(x,y,color):
    drawer.goto(x,y)
    drawer.color(color)
    drawer.setheading(0)
    drawer.pendown()
    drawer.begin_fill()
    for _ in range(4):
        drawer.forward(TILE)
        drawer.right(90)
    drawer.end_fill()
    drawer.penup()


def draw_dot(x,y,size,color):
    drawer.goto(x,y)
    drawer.dot(size,color)


def draw_pacman():
    px = pac["x"]*TILE - WIDTH*TILE/2 + TILE/2
    py = HEIGHT*TILE/2 - pac["y"]*TILE - TILE/2
    drawer.goto(px,py)
    drawer.dot(14, "yellow")


def draw_ghost(g):
    px = g["x"]*TILE - WIDTH*TILE/2 + TILE/2
    py = HEIGHT*TILE/2 - g["y"]*TILE - TILE/2
    if g["eaten"]:
        return
    color = "blue" if g["fright"] else g["color"]
    drawer.goto(px,py)
    drawer.dot(14,color)

# ------------------------------------------------------------
# HELPERS
# ------------------------------------------------------------

def is_wall(x,y):
    x=int(round(x)); y=int(round(y))
    if x<0 or x>=WIDTH or y<0 or y>=HEIGHT:
        return True
    return board[y][x]==1

# ------------------------------------------------------------
# INPUT
# ------------------------------------------------------------

def go_left(): pac.update({"dx":-1,"dy":0})
def go_right(): pac.update({"dx":1,"dy":0})
def go_up(): pac.update({"dx":0,"dy":-1})
def go_down(): pac.update({"dx":0,"dy":1})

wn.listen()
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")

# ------------------------------------------------------------
# PATHFINDING
# ------------------------------------------------------------

def choose_dir_toward(g, tx, ty):
    dirs=[(1,0),(-1,0),(0,1),(0,-1)]
    best=None
    bestdist=9999
    for dx,dy in dirs:
        nx=g["x"]+dx; ny=g["y"]+dy
        if not is_wall(nx,ny):
            d=abs(nx-tx)+abs(ny-ty)
            if d<bestdist:
                bestdist=d
                best=(dx,dy)
    return best

# ------------------------------------------------------------
# GAME LOOP
# ------------------------------------------------------------

def update():
    global score

    nx = pac["x"] + pac["dx"]
    ny = pac["y"] + pac["dy"]

    if not is_wall(nx, ny):
        pac["x"], pac["y"] = nx, ny
        tile = board[int(ny)][int(nx)]
        if tile == 2:
            board[int(ny)][int(nx)] = 0
            score += 10
        elif tile == 3:
            board[int(ny)][int(nx)] = 0
            score += 50
            pac["powered"] = FRIGHT_DURATION
            for g in ghosts:
                g["fright"] = True
                g["fright_timer"] = FRIGHT_DURATION
                g["speed"] = GHOST_FRIGHT_SPEED

    for g in ghosts:
        # Handle fright timer
        if g["fright"]:
            g["fright_timer"] -= 1
            if g["fright_timer"] <= 0:
                g["fright"] = False
                g["speed"] = GHOST_NORMAL_SPEED

        if g["eaten"]:
            # send ghost to home position
            if (g["x"], g["y"]) == (g["home_x"], g["home_y"]):
                g["eaten"] = False
                g["fright"] = False
                g["speed"] = GHOST_NORMAL_SPEED
            else:
                best = choose_dir_toward(g,g["home_x"], g["home_y"])
                if best:
                    g["dx"], g["dy"] = best
                g["x"] += g["dx"]
                g["y"] += g["dy"]
            continue

        move_chance = random.random()
        if g["fright"] or move_chance < g["speed"]:
            if g["fright"]:
                dirs=[(1,0),(-1,0),(0,1),(0,-1)]
                random.shuffle(dirs)
                for dx,dy in dirs:
                    if not is_wall(g["x"]+dx,g["y"]+dy):
                        g["dx"],g["dy"] = dx,dy
                        break
            else:
                best = choose_dir_toward(g,pac["x"],pac["y"])
                if best:
                    g["dx"], g["dy"] = best

            gx = g["x"] + g["dx"]
            gy = g["y"] + g["dy"]
            if not is_wall(gx,gy):
                g["x"], g["y"] = gx, gy

        if abs(g["x"] - pac["x"]) < 0.5 and abs(g["y"] - pac["y"]) < 0.5:
            if pac.get("powered",0) > 0 and g["fright"]:
                score += 200
                g["eaten"] = True
                g["fright"] = False
                g["speed"] = GHOST_NORMAL_SPEED
            elif not g["fright"]:
                wn.bye()
                print("Game Over — Score:", score)
                return

    draw()
    wn.ontimer(update,120)

# ------------------------------------------------------------
# START GAME
# ------------------------------------------------------------
draw()
update()
wn.mainloop()
