import turtle

# Create the screen (the window the turtle draws in). Do not modify.
screen = turtle.Screen() 


# --- Setup code. Do not modify. ---
# Turtle draws inside a regular window. The two following lines
# find that window and make it stay on top of Thonny, so you can
# watch your drawing without it hiding behind other windows.
root = screen.getcanvas().winfo_toplevel()   # get the turtle window
root.attributes("-topmost", True)            # keep it in front
# --- End of setup code ---

# --- Enter your code here ---

f = turtle.Turtle()

for i in range(4):
    
    if i % 4 == 0:
        f.pencolor('red')
    elif i % 4 == 1:
        f.pencolor('orange')
    elif i % 4 == 2:
        f.pencolor('blue')
    elif i % 4 == 3:
        f.pencolor('green')
    
    f.forward(45)
    f.left(90)
    f.forward(60)
    f.left(143)
    f.forward(75)
    f.left(120)
    
    add_x = - 10 - (10 * i)
    add_y = 10 + (10 * i)
    
    f.penup()
    f.goto(0 + add_x, 0 + add_y)
    f.setheading(0)
    f.pendown()


# better solution:
#
#colors = ['green', 'red', 'orange', 'purple']
#
#for color in colors:
#    t.pencolor(color)
#    
#    f.forward(200)
#    f.left(90)
#    f.forward(200)
#    f.left(135) #exterior angle
#    f.forward(282.84) #hypotenous
#    f.setheading(0) #points the turtle east
#    
#    current_x_pos = t.xcor()
#    current_y_pos = t.ycor()
#    
#    f.penup()
#    f.goto(current_x_pos - 20, current_y_pos + 20)
#    f.pendown()
    
    