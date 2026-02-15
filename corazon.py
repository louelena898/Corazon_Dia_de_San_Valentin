"""
Proyecto: Animación Corazón Día de San Valentín
Descripción: Programa en Python usando Turtle que genera una animación de corazones con un mensaje.
"""

# Importaciones
from math import sin, pi
import turtle

t = turtle.Turtle() # Crea el objeto principal que dibujará en pantalla
wn = turtle.Screen() # Crea la ventana donde se mostrará la animación
t.shape("turtle") # Define la forma del cursor como turtle
wn.bgcolor("lavender blush")  # Color de fondo
t.speed(2) # Velocidad de la animación
turtle.setup(500, 500) # Márgenes de la ventana

# Funcion colores
colores = ["yellow", "light pink", "deep pink", "magenta", "pink", "orange", "red"]

def color(repetition):
    # Cambia el color del lápiz según la repetición actual.
    # Se usa el operador módulo (%) para recorrer la lista de colores y repetirlos hasta el final.
    t.pencolor(colores[repetition % len(colores)])


# Función para posicionar la figura en coordenadas personalizadas
def at(x, y):
    t.penup() # Levanta el lápiz para evitar dibujar mientras se mueve
    t.home() # Regresa la tortuga al centro (0,0) y orientación original
    t.forward(x) # Se mueve en el eje X
    t.left(90) # Gira 90 grados para moverse verticalmente
    t.forward(y) # Se mueve en el eje Y
    t.pendown() # Baja el lápiz para comenzar a dibujar

# Función que dibuja la forma de un corazón
def corazon(size, angle):
    """
    Dibuja un corazón utilizando líneas rectas y arcos circulares.

    Parámetros:
    size (int o float): Tamaño del corazón (longitud de los lados).
    angle (int o float): Ángulo que determina la inclinación y curvatura del corazón.
    
    Retorna: None. La función dibuja directamente sobre la pantalla usando Turtle.
    """

    t.pensize(5)
    
    # Cálculo del radio de los arcos usando funciones trigonométricas
    radius = size * sin(angle * pi / 180) / (1 + sin((90 - angle) * pi / 180))
    
    # Dibuja la primera mitad del corazón
    t.right(angle)
    t.forward(size)
    t.circle(radius, 180 + angle)
    
    # Dibuja la segunda mitad del corazón
    t.right(180)
    t.circle(radius, 180 + angle)
    t.forward(size)
    
    # Restaura la orientación original
    t.left(180 - angle)


# Función que genera la animación de múltiples corazones
def corazones():
    """
    Genera una animación dibujando varios corazones
    con tamaños y colores variables.

    Utiliza un bucle para crear un efecto de repetición
    y desplazamiento vertical.
    
    Retorna: None.
    """

    # Elimina el retraso entre trazos para hacer la animación más fluida
    turtle.delay(0)

    for iteration in range(1, 14):
        # Cambia el color según la iteración
        color(iteration)

        # Ajusta la posición vertical en cada repetición
        at(0, iteration * -5)
        
        # Dibuja el corazón con tamaño creciente
        corazon(iteration * 10, 45)

t.penup()

t.goto(0,150) # Posiciona el turtle para escribir el título

t.color("red") # Color del texto

t.write("Esto es para ti:", align="center", font=("Arial", 24, "bold")) # Texto, alineacion, fuente, tamano y negrita

t.goto(1,-125)

corazones() #Animacion corazones

t.penup()
t.goto(0,-100)
t.color("brown")
t.write("Las rosas son rojas", align="center", font=("Arial", 16, "bold"))
t.goto(1,-125)
t.write("Las violetas son azules", align="center", font=("Arial", 16, "bold"))
t.goto(2,-150)
t.write("El azúcar es dulce", align="center", font=("Arial", 16, "bold"))
t.goto(3,-175)
t.write("Y tú también lo eres", align="center", font=("Arial", 16, "bold"))
t.goto(4,-200)
t.color("red")
t.write("¡Feliz día de San Valentín!", align="center", font=("Arial", 16, "bold"))
t.color("white")
t.goto(0,-300)

#Finaliza la animacion y evita que el programa se cierre
turtle.done()

#Codigo: Esta basado en el codigo de Code With Curious y fue adaptado y modificado por louelena898
#Enlace: https://codewithcurious.com/projects/valentine-day-project-using-python-turtle/
#Gracias por utilizar este programa. Atte. Lourdes :)