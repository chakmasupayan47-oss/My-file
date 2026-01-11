import turtle, random
t=turtle.Turtle();t.speed(0);
t.width(2); t.hideturtle()
turtle.bgcolor("#1a1a2e")
t.penup();t.goto(0,-120);t.setheading(140);
t.pendown()
t.color("#ff4d6d","#ff4d6d");t.begin_fill()
t.forward(180);t.circle(-90,200);t.left(120)
t.circle(-90,200);t.forward(180);t.end_fill()
t.penup();t.goto(0,40);t.color("white")
t.write("I love You", align="center",
        font=("Arial", 20, "bold"))
t.color("yellow")
t.penup();t.goto(0,10);t.color("white")
t.write("Supayan", align="center",
        font=("Arial", 20, "bold"))
t.color("yellow")
for i in range(30):
  t.penup(); t.goto(random.randint(-250,250),
                    random.randint(-250,250))
  t.dot(random.randint(5,20))
turtle.done()