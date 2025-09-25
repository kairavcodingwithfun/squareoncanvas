import turtle
turtle.Screen().bgcolor("yellow")
sc=turtle.Screen()
sc.setup(400,300)
turtle.title("welcome")
board=turtle.Turtle()
for i in range(4):
 board.forward(100)
 board.left(90)
 i=i+1
turtle.exitonclick()
