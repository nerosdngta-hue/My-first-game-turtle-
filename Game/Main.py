import turtle

screen = turtle.Screen()
screen.setup(600,600)
screen.title("Ali draw")
screen.bgcolor("black")

text = screen.textinput("Admin panel","Command")

color = "red"

t = turtle.Turtle()
t.pencolor(color)
t.speed(1)
t.pensize(10)

while True:
    if text.lower() == "dot":
     t.dot(100,color)
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "circle":
     t.circle(100)
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "rcircle":
     t.circle(-100)
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "bdot":
     t.dot(200,color)
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "hdot":
     t.dot(300,color)
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "bg":
     screen.bgcolor(color)
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "restart":
     t.reset()
     screen.bgcolor("black")
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "green":
     color = "green"
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "red":
     color = "red"
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "purple":
     color = "purple"
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "blue":
     color = "blue"
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "orange":
     color = "orange"
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "black":
     color = "black"
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "white":
     color = "white"
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "gray":
     color = "gray"
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "green":
     color = "green"
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "yellow":
     color = "yellow"
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "bangladesh":
     t.reset()
     t.dot(300,"red")
     screen.bgcolor("green")
     text = screen.textinput("Admin panel","Command")
    elif text.lower() == "japan":
     t.reset()
     t.dot(300,"red")
     screen.bgcolor("white")
     text = screen.textinput("Admin panel","Command")
    else:
     text = screen.textinput("Admin panel","Command")

screen.mainloop()