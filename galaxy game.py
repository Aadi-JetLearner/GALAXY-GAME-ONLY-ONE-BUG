import pgzrun
import time
import random
BULLETS = []
BUGS = []
Score = 0


HEIGHT = 500
WIDTH = 570

p = Actor("w")
BUGS.append(p)
x = random.randint(0,570)
y = 0
p.pos = x,y

s = Actor("ww")
x = 295
y = 470
s.pos = x,y

def draw():
    global Score 
    screen.clear()
    screen.blit("www", (0,0))
    for items in BUGS:
        items.draw()
    screen.draw.text("Score: {}".  format(Score), (20, 10))

    s.draw()
    for i in BULLETS:
        i.draw()
    


def update():
    if keyboard.left:
        if s.x > 0:
            s.x = s.x - 10
    if keyboard.right:
        if s.x < 570:
            s.x = s.x + 10
    for i in BULLETS:
        i.y = i.y - 5
        if i.y < 0:
            BULLETS.remove(i)
    for items in BUGS:
        if items.y < 500:
             items.y = items.y + 5
             for i in BULLETS:
                 if i.colliderect(items):
                     global Score
                     Score = Score + 1
                     BUGS.remove(items)
                     
                     BULLETS.remove(i)
        else:
            items.y = -50
            items.x = random.randint(0,570)
def on_key_down(key):
    if key == keys.SPACE:
        b = Actor("bullet")
        BULLETS.append(b)
        BULLETS[-1].x = s.x
        BULLETS[-1].y = s.y - 50
    


        
    
        
    

pgzrun.go()