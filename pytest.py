from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random

player_health = 100
app = Ursina()

window.title = "GTA Beach LA (MP3 Audio Version)"

# =========================
# WORLD
# =========================
MAP_SIZE = 220
NPC_COUNT = 70

Sky(color=color.rgb(135, 206, 235))

ground = Entity(
    model='plane',
    scale=MAP_SIZE,
    texture='white_cube',
    color=color.rgb(194, 178, 128),
    collider='box'
)

water = Entity(
    model='plane',
    scale=MAP_SIZE,
    y=-1,
    color=color.rgb(0, 120, 200)
)

# Roads
for i in range(-MAP_SIZE, MAP_SIZE, 25):
    Entity(model='cube', scale=(MAP_SIZE, 0.1, 6), position=(0,0.05,i), color=color.black)
    Entity(model='cube', scale=(6, 0.1, MAP_SIZE), position=(i,0.05,0), color=color.black)

# =========================
# PLAYER
# =========================
player = FirstPersonController()
player.speed = 7
player.gravity = 1

# =========================
# CAR
# =========================
car = Entity(
    model='cube',
    color=color.red,
    scale=(2,1,4),
    position=(10,1,10),
    collider='box'
)

car_speed = 0
car_max_speed = 18
car_turn_speed = 120
in_car = False
camera_offset = Vec3(0, 5, -12)
camera_smooth = 5

# =========================
# AUDIO (MP3 GUNSHOT)
# =========================
gun_sound = Audio(
    'gunshot.mp3',
    autoplay=False,
    loop=False,
    volume=0.6
)

# =========================
# NPC
# =========================
class NPC(Entity):
    def __init__(self, position=(0,0,0)):
        super().__init__(
            model='cube',
            color=color.azure,
            scale=(1,2,1),
            position=position,
            collider='box'
        )
        self.direction = Vec3(random.uniform(-1,1),0,random.uniform(-1,1)).normalized()
        self.speed = random.uniform(2,5)
        self.timer = 0
        self.health = 100
        self.gun_range = 50
        # retaliation state
        self.retaliate_pending = False
        self.retaliate_timer = 0
        self.retaliate_delay = 0
        self.accuracy = 0.7  # 70% chance to hit

    def update(self):
        self.timer += time.dt

        if self.timer > random.uniform(1,2):
            self.direction = Vec3(random.uniform(-1,1),0,random.uniform(-1,1)).normalized()
            self.timer = 0

        move = self.direction * self.speed * time.dt
        self.position += move

        if self.intersects().hit:
            self.position -= move
            self.direction *= -1

        # handle delayed retaliation (if flagged)
        if self.retaliate_pending:
            self.retaliate_timer += time.dt
            if self.retaliate_timer >= self.retaliate_delay:
                # perform retaliatory shot with miss chance
                dir_to_player = (player.position - self.position).normalized()
                if random.random() > self.accuracy:
                    # miss: add random spread
                    spread = Vec3(random.uniform(-0.4,0.4), random.uniform(-0.2,0.2), random.uniform(-0.4,0.4))
                    dir_to_player = (dir_to_player + spread).normalized()

                nb = Entity(
                    model='sphere',
                    color=color.red,
                    scale=0.15,
                    position=self.position + Vec3(0,1.2,0),
                    collider='box'
                )
                nb.direction = dir_to_player
                nb.owner = self
                bullets.append(nb)
                gun_sound.play()

                # reset retaliation state
                self.retaliate_pending = False
                self.retaliate_timer = 0

        

npcs = [
    NPC(position=(random.uniform(-MAP_SIZE,MAP_SIZE),1,random.uniform(-MAP_SIZE,MAP_SIZE)))
    for _ in range(NPC_COUNT)
]

# =========================
# BULLETS
# =========================
bullets = []

# =========================
# HUD
# =========================
hud = Text(text='', position=window.top_left + Vec2(0.05,-0.05), scale=1.5)
crosshair = Text('+', position=window.center, scale=2)

wanted_level = 0

# Health bar UI (top center)
hb_width = 0.4
hb_height = 0.03
health_bar_bg = Entity(parent=camera.ui, model='quad', color=color.dark_gray, scale=(hb_width, hb_height), position=Vec3(0, 0.45, 0))
health_bar_fg = Entity(parent=camera.ui, model='quad', color=color.lime, scale=(hb_width * (player_health/100), hb_height), position=Vec3(- (hb_width - hb_width*(player_health/100))/2, 0.45, 0))

# =========================
# INPUT
# =========================
def input(key):
    global in_car

    if key == 'e':
        if not in_car and distance(player.position, car.position) < 4:
            in_car = True
            player.enabled = False

        elif in_car:
            in_car = False
            player.position = car.position + Vec3(2,2,0)
            player.rotation_y = car.rotation_y
            player.camera_pivot.rotation_x = 0
            player.enabled = True
            camera.parent = player.camera_pivot
            camera.position = Vec3.zero
            camera.rotation = Vec3.zero

    # 🔫 SHOOT + MP3 SOUND
    if key == 'left mouse down' and not in_car:
        bullet = Entity(
            model='sphere',
            color=color.yellow,
            scale=0.2,
            position=player.position + Vec3(0,1.5,0),
            collider='box'
        )
        bullet.direction = camera.forward
        bullet.owner = 'player'
        bullets.append(bullet)

        gun_sound.stop()
        gun_sound.play()
        

# =========================
# UPDATE LOOP
# =========================
def update():
    global car_speed, wanted_level, player_health

    # ================= CAR =================
    if in_car:
        target = 0

        if held_keys['w']:
            target = car_max_speed
        elif held_keys['s']:
            target = -car_max_speed/2

        car_speed = lerp(car_speed, target, time.dt * 3)

        if abs(car_speed) > 0.5:
            car.rotation_y += (held_keys['d'] - held_keys['a']) * car_turn_speed * time.dt

        car.position += car.forward * car_speed * time.dt

        if car.intersects().hit:
            car.position -= car.forward * car_speed * time.dt
            car_speed = 0

        # third-person camera follow
        target_camera_position = car.position - car.forward * 12 + Vec3(0, 5, 0)
        camera.position = lerp(camera.position, target_camera_position, time.dt * camera_smooth)
        camera.look_at(car.position + Vec3(0, 1, 0))

        # RUN OVER NPCS
        for npc in npcs[:]:
            if distance(car.position, npc.position) < 2:
                npc.health -= 100
                npc.color = color.red
                npc.animate_y(npc.y - 1, duration=0.2)

                if npc.health <= 0:
                    destroy(npc)
                    npcs.remove(npc)
                    wanted_level += 1

    # ================= NPCS =================
    for npc in npcs:
        npc.update()

    # ================= BULLETS =================
    for b in bullets[:]:
        b.position += b.direction * 50 * time.dt

        # proximity fallback: if NPC bullet passes close to player or car, register hit
        owner = getattr(b, 'owner', None)
        if owner != 'player':
            if distance(b.position, player.position) < 1.2:
                player_health -= 5
                if player_health <= 0:
                    player.enabled = False
                    hud.text = 'You died!'
                destroy(b)
                bullets.remove(b)
                continue
            if distance(b.position, car.position) < 1.5:
                wanted_level += 1
                destroy(b)
                bullets.remove(b)
                continue

        hit = b.intersects()

        if hit.hit:
            owner = getattr(b, 'owner', None)

            # player's bullet hitting NPCs
            if owner == 'player':
                target = None
                if hit.entity in npcs:
                    target = hit.entity
                else:
                    # walk up parent chain to find npc Entity
                    e = hit.entity
                    while e is not None:
                        if e in npcs:
                            target = e
                            break
                        e = getattr(e, 'parent', None)

                if target is not None:
                    target.health -= 50
                    target.color = color.red

                    if target.health <= 0:
                        destroy(target)
                        if target in npcs:
                            npcs.remove(target)
                    else:
                        # only the hit NPC will retaliate after a short delay
                        target.retaliate_pending = True
                        target.retaliate_timer = 0
                        target.retaliate_delay = random.uniform(0.2, 0.8)

            else:
                # NPC bullet hitting player (robust detection via parent chain)
                player_hit = False
                if hit.entity == player:
                    player_hit = True
                else:
                    e = hit.entity
                    while e is not None:
                        if e == player:
                            player_hit = True
                            break
                        e = getattr(e, 'parent', None)

                if player_hit:
                    player_health -= 5
                    if player_health <= 0:
                        player.enabled = False
                        hud.text = 'You died!'

                # NPC bullet hitting car (bump wanted level)
                car_hit = False
                if hit.entity == car:
                    car_hit = True
                else:
                    e = hit.entity
                    while e is not None:
                        if e == car:
                            car_hit = True
                            break
                        e = getattr(e, 'parent', None)
                if car_hit:
                    wanted_level += 1

            destroy(b)
            bullets.remove(b)

    # ================= HUD =================
    hud.text = f'NPCs: {len(npcs)}  Wanted: {wanted_level}  Health: {player_health}'
    # update health bar
    hp_frac = max(0, min(1, player_health / 100))
    health_bar_fg.scale_x = hb_width * hp_frac
    health_bar_fg.position = Vec3(- (hb_width - health_bar_fg.scale_x) / 2, 0.45, 0)

# =========================
# RUN
# =========================
app.run()