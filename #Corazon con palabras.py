#Corazon con palabras
import turtle
import random
import math

ventana = turtle.Screen()
ventana.bgcolor("#000000")

tortuga = turtle.Turtle()
tortuga.speed(0)
tortuga.hideturtle()
    #Nombre o frase que quieres poner
palabra = "x te querooo" 
colores = ["#FF0000"]

tortuga.penup()
tortuga.goto(0, -200)
tortuga.pendown()
    #tamaño del corazón 
for angulo in range(0, 360, 5):
    tortuga.penup()
    rad = math.radians(angulo)
    x = 16 * (math.sin(rad))**3
    y = 13 * math.cos(rad) - 5 * math.cos(2*rad) - 2 * math.cos(3*rad) - math.cos(4*rad)
    x *= 20
    y *= 20
    tortuga.goto(x, y - 100)
    tortuga.color(random.choice(colores))
    tortuga.write(palabra, align="center", font=("Arial", 14, "bold"))

turtle.done()

