# SAKURA-NEON
import turtle
import math

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#0a0a2e")
screen.title("Bunga Sakura Neon")


t = turtle.Turtle()
t.speed(50)
t.hideturtle()
t.pensize(2)

colors = ["#00f5ff", "#ff2a2a", "#ffe600", "#2aff66", "#00f5ff", "#ff2a2a", "#ffe600", "#ff00e5", "#9b00ff"]

def draw_petal(angle_deg, length, width, color):
    ang = math.radians(angle_deg)
    cos_a = math.cos(ang)
    sin_a = math.sin(ang)
    points = []

    for i in range(21):
        s = i / 20
        u = length * s
        v = width * math.sin(math.pi * s)
        x = u * cos_a - v * sin_a
        y = u * sin_a + v * cos_a
        points.append((x, y))

    for i in range(20, -1, -1):
        s = i / 20
        u = length * s
        v = -width * math.sin(math.pi * s)
        x = u * cos_a - v * sin_a
        y = u * sin_a + v * cos_a
        points.append((x, y))

    t.pencolor(color)
    t.penup
    t.goto(points[0])
    t.pendown()
    for x, y in points[1:]:
        t.goto(x, y)

for layer in range(9):
    length = 320 - layer * 32
    width = length * 0.24
    color = colors[layer]

    for petal in range(8):
        draw_petal(petal * 45, length, width, color)

turtle.done()
