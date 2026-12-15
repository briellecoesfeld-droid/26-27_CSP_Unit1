# import turtle
import turtle as trtl

maze_drawer = trtl.Turtle()
maze_drawer.left(90)
maze_drawer.pensize(5)

# defaults
num_walls = 25
wall_length = 15
increment = 15

for steps in range(num_walls):
    # increment wall length
    wall_length += increment
    if steps > 4:
        # draw to the start of the door
        maze_drawer.forward(10)
        maze_drawer.penup()
        maze_drawer.forward(increment * 2)
        maze_drawer.pendown()
        # draw the rest of the wall
        maze_drawer.forward(wall_length - 10 - (increment * 2))
    else:
        maze_drawer.forward(wall_length)
        # turn maze_drawer left for next wall
    maze_drawer.left(90)


maze_drawer.hideturtle()

# create screen and make it persist
trtl.mainloop()
wn.mainloop()