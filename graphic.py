import math
from turtle import *

tracer(10)
bgcolor('cyrian')

for i in range(43000):
    color('green')
    t = i/46
    x = 25 * math.cos(5*t) * math.sin(t)
    y = 25 * math.sin(5*t) * math.cos(t)
    goto(x*10, y*10)
    goto(0, 0)
    done()