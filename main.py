from panda3d.core import loadPrcFileData

# Configurare antialiasing (claritate marita, cu impact asupra performantei,
# dar ceva ce se foloseste pentru scene din jocurile video)
loadPrcFileData('', 'framebuffer-multisample 1')
loadPrcFileData('', 'multisamples 16')

from ursina import *
import random

# Functie ajustare culori (din 0-255 in 0-1)
def RGB(r, g, b, a=255):
    return color.rgba(r / 255, g / 255, b / 255, a / 255)

# Initializam aplicatia (cu Ursina, nu sunt fan Three.js)
app = Ursina(title='Oras Nocturn Low-Poly', vsync=True)
window.color = RGB(5, 8, 22) # cer nocturn inchis

# Luminile globale
AmbientLight(color=RGB(18, 18, 50)) # ambianta albastruie de noapte

# Solul / Podeaua
Entity(
    model='plane',
    scale=70,
    color=RGB(16, 18, 24),
)

# Strada
ROAD_COLOR = RGB(28, 30, 36)
for i in range(-3, 4):
    Entity(model='cube', scale=(0.22, 0.006, 65),
           position=(i * 5, 0.003, 0),  color=ROAD_COLOR)
    Entity(model='cube', scale=(65, 0.006, 0.22),
           position=(0, 0.003, i * 5),  color=ROAD_COLOR)

# Paleta de culori pentru cladiri si ferestre, se pot modifica cu usurinta pentru a schimba atmosfera generala a scenei.
WALL_COLORS = [
    RGB(35, 38, 53), RGB(42, 40, 58), RGB(28, 32, 50),
    RGB(44, 42, 57), RGB(38, 35, 52),
]

WINDOW_COLORS = [
    RGB(255, 235, 140),   # galben cald
    RGB(255, 205,  90),   # portocaliu
    RGB(190, 215, 255),   # alb-albastrui
    RGB(255, 175,  80),   # chihlimbar (aparent asa a descris Gemini culoarea care a iesit din aceste valori)
]

# Functie generare cladire cu dimensiuni si pozitie usor variate, pentru a crea un aspect mai natural al orasului
def make_building(cx: float, cz: float) -> None:
    w = random.uniform(0.85, 1.95)
    d = random.uniform(0.85, 1.95)
    h = random.uniform(2.0, 8.5)
    bx = cx + random.uniform(-0.35, 0.35)
    bz = cz + random.uniform(-0.35, 0.35)

    # Corp cladire
    Entity(model='cube', scale=(w, h, d), position=(bx, h / 2, bz), color=random.choice(WALL_COLORS))

    # Ferestre (pe toate 4 partile)
    floors    = max(2, int(h / 0.85))
    wins_w    = max(1, int(w / 0.55))
    wins_d    = max(1, int(d / 0.55))

    for fl in range(floors):
        y = fl * (h / floors) + 0.38

        # Fatade fata / spate
        for col_i in range(wins_w):
            xoff = (col_i - (wins_w - 1) / 2) * (w / wins_w)
            ww, wh = w / wins_w * 0.52, h / floors * 0.52
            for zf in (bz + d / 2 + 0.006, bz - d / 2 - 0.006):
                if random.random() < 0.55:
                    Entity(model='quad', scale=(ww, wh), position=(bx + xoff, y, zf), color=random.choice(WINDOW_COLORS))

        # Fatade stanga / dreapta
        for col_i in range(wins_d):
            zoff = (col_i - (wins_d - 1) / 2) * (d / wins_d)
            ww, wh = d / wins_d * 0.52, h / floors * 0.52
            for xf in (bx + w / 2 + 0.006, bx - w / 2 - 0.006):
                if random.random() < 0.55:
                    Entity(model='quad', scale=(ww, wh), rotation_y=90, position=(xf, y, bz + zoff), color=random.choice(WINDOW_COLORS))


# Plasam cladirile pe grid / plan / strada
random.seed(42)

for gx in range(-3, 4):
    for gz in range(-3, 4):
        if random.random() < 0.10:
            continue
        make_building(gx * 5, gz * 5)


# Felinarele (luminile stradale)
LIGHT_POSITIONS = [
    (-2.4, -2.4), ( 2.4, -2.4), (-2.4,  2.4), ( 2.4,  2.4),
    ( 0.0, -5.0), ( 0.0,  5.0), (-5.0,  0.0), ( 5.0,  0.0),
    (-7.4, -7.4), ( 7.4, -7.4), (-7.4,  7.4), ( 7.4,  7.4),
]

POLE_H = 2.3
for lx, lz in LIGHT_POSITIONS:
    Entity(model='cube', scale=(0.07, POLE_H, 0.07), position=(lx, POLE_H / 2, lz), color=RGB(60, 62, 72))
    Entity(model='sphere', scale=0.19, position=(lx, POLE_H + 0.12, lz), color=RGB(255, 248, 200))
    PointLight(position=(lx, POLE_H, lz), color=RGB(255, 228, 148, 255))


# ── Camera (Perspectiva Corecta + Control Liber) ──────────────────────────
# NOTA: Aceasta fiind considerata o scena dintr-un joc, folosim EditorCamera. 
# Perspectiva vizuala a camerei (look around) se poate misca DOAR daca tii apasat Click Dreapta.
# Acest comportament este specific multor jocuri 3D de strategie/RPG, 
# permitand cursorului sa ramana liber pentru alte interactiuni cand nu tii click-ul apasat.

cam = EditorCamera()
cam.position = Vec3(0, 5, 0)  
cam.distance = 26             
cam.rotation_x = 0            
cam.rotation_y = 130.0        

_state = {'auto_rotate': True}
_ROTATION_SPEED = 7
_MOVE_SPEED = 15  # Viteza cu care se va deplasa camera cu WASD

def update():
    if _state['auto_rotate']:
        cam.rotation_y += time.dt * _ROTATION_SPEED

    # Miscare manuala complet independenta de click dreapta
    if held_keys['w'] or held_keys['s'] or held_keys['a'] or held_keys['d'] or held_keys['q'] or held_keys['e']:
        _state['auto_rotate'] = False # Oprim rotația daca apesam vreo directie
        
        if held_keys['w']: cam.position += cam.forward * time.dt * _MOVE_SPEED
        if held_keys['s']: cam.position += cam.back * time.dt * _MOVE_SPEED
        if held_keys['a']: cam.position += cam.left * time.dt * _MOVE_SPEED
        if held_keys['d']: cam.position += cam.right * time.dt * _MOVE_SPEED
        
        # Control altitudine / inaltime camera (perspectiva de joc)
        if held_keys['e']: cam.position += cam.up * time.dt * _MOVE_SPEED
        if held_keys['q']: cam.position += cam.down * time.dt * _MOVE_SPEED


def input(key):
    # Doar click-urile si scroll-ul (nu tastele) sunt prinse aici pentru oprirea rotatiei
    interact_keys = ['right mouse down', 'middle mouse down', 'left mouse down', 'scroll up', 'scroll down']
    
    if key in interact_keys:
        _state['auto_rotate'] = False

    if key == 'space':
        _state['auto_rotate'] = not _state['auto_rotate']
        
    if key == 'escape':
        application.quit()


# HUD / Instructiuni
Text('WASD+QE: Miscare  |  Tine Click Dr: Rotire perspectiva (stil joc)  |  SCROLL: Zoom  |  SPACE: Auto-Rotatie',
     origin=(0, 0), position=(0, -0.45), scale=0.8,
     color=RGB(180, 180, 220, 180))

app.run()