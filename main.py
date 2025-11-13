from myFunctions import*
from random import randint
turtle.colormode(255)
turtle.bgcolor("purple")
turtle.tracer(0)
#bob.speed(0)
r = randint(0,255)
g = randint(0,255)
b = randint(0,255)

#HI

jump(-300,-300)
for times in range(60):
    borderA = (times*4,g,times*4)
    radius = 15
    circle(radius, borderA)
    jump(-300,times*10-300)

jump(-300, 0)
for times in range(30):
    borderB = (times*8,times*8,b)
    circle(radius,borderB)
    jump(times*10-300,0)

jump(-15,-300)
for times in range(60):
    borderC = (r,times*4,times*4)
    circle(radius, borderC)
    jump(-15,times*10-300)

jump(50,300)
for times in range(40):
    borderD = (b,times*6,times*6)
    circle(radius,borderD)
    jump(times*10+50,300)


jump(250,-300)
for times in range(60):
    borderE = (times*4,r,times*4)
    circle(radius,borderE)
    jump(250,times*10-300)

jump(50,-300)
for times in range(40):
    borderF = (times*6,times*6,g)
    circle(radius,borderF)
    jump(times*10+50,-300)

#box around word

jump(-450,-350)
for times in range(125):
    borderG = (g,times*2,times*2)
    circle(radius,borderG)
    jump(times*8-450,-350)

jump(-450,-350)
for times in range(125):
    borderH = (times*2,r,times*2)
    circle(radius,borderH)
    jump(-450,times*6-350)

jump(-450,400)
for times in range(125):
    borderI = (times*2,times*2,b)
    circle(radius,borderI)
    jump(times*8-450,400)

jump(540,-350)
for times in range(125):
    borderJ = (times*2,times*2,times*2)
    circle(radius,borderJ)
    jump(540,times*6-350)
'''
#image
for times in range(10):
    x2 = randint(-450,450)
    y2 = randint(-300,300)
    jump(x2,y2)
    amogus(10)
'''
#among us made of amongus
jump(0,0)
amogus(10)
jump(25,25)
amogus(10)
jump(50,25)
amogus(10)
jump(75,25)
amogus(10)
jump(100,0)
amogus(10)
jump(100,-40)
amogus(10)
jump(100,-80)
amogus(10)
jump(100,-120)
amogus(10)
jump(75,-150)
amogus(10)
jump(50,-120)
amogus(10)
jump(25,-150)
amogus(10)
jump(0,-120)
amogus(10)
jump(0,-80)
amogus(10)
jump(0,-40)
amogus(10)
for times in range(6):
    jump(50,-50)
    amogus(3)
    bob.left(60)
