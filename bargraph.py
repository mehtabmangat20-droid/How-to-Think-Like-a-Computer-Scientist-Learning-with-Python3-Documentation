#Create a turtle bar chart program so that the bar for any value of 200 or more is filled with red, values between [100 and 200) are filled with yellow, and bars representing values less than 100 are filled with green.
import turtle
alex = turtle.Turtle()
wn = turtle.Screen()
wn.bgcolor("black")
alex.color("white")
alex.speed(10)
alex.pensize(1)

alex.penup()
alex.forward(-300)
alex.pendown()
xs = [50, 80 , 150, 200, 230, 170, 140, 300, 40, 120, 210, 100, 250, 130, 20]

def bar(t, height):
    t.begin_fill()
    t.left(90)
    t.forward(height)
    t.write("   " + str(height))
    t.right(90)
    t.forward(30)
    t.right(90)
    t.forward(height)
    t.left(90)
    t.end_fill()
    t.penup()
    t.forward(10)
    t.pendown()

for i in xs:
    if i >= 200:
        alex.color("white", "red")
    elif 100 < i < 200 :
        alex.color("white", "yellow")
    else:
        alex.color("white","green")    
    bar(alex, i)    
wn.mainloop()
