# import turtle
import turtle as trtl
import random as rand

maze_drawer = trtl.Turtle()
maze_drawer.left(90)
maze_drawer.pensize(5)

# defaults
num_walls = 25
wall_length = 15
increment = 15

# functions
def draw_door():
    maze_drawer.penup()
    maze_drawer.forward(increment * 2)
    maze_drawer.pendown()

def draw_barrier():
    maze_drawer.left(90)
    maze_drawer.forward(increment * 2)
    maze_drawer.backward(increment * 2)
    maze_drawer.right(90)

for steps in range(num_walls):
    # increment wall length
    wall_length += increment

    if steps > 4:
        # randomize start of the door
        door_start = rand.randint(increment * 2, wall_length - (increment * 2))
        barrier_start = rand.randint(increment * 2, wall_length)

        # keep regenerating until they are not equal
        # while (door_start == barrier_start)
        while(abs(door_start - barrier_start) < (increment * 2)):
            door_start = rand.randint(increment * 2, wall_length - (increment * 2))
            barrier_start = rand.randint(increment * 2, wall_length)

        # if the door is first
        if door_start < barrier_start:

            # draw to the start of the door
            maze_drawer.forward(door_start)

            # draw door
            draw_door()

            # 40 past the door
            maze_drawer.forward(barrier_start - door_start - (increment * 2))

            # make barrier
            maze_drawer.left(90)
            maze_drawer.forward(increment*2)
            maze_drawer.backward(increment*2)
            maze_drawer.right(90)

            # draw the rest of the wall
            maze_drawer.forward(wall_length - door_start - (increment * 2) - barrier_start)

        # barrier comes first
        else:
            # move to barricade start
            maze_drawer.forward(rand.randint(0, wall_length))

            # barrier
            maze_drawer.left(90)
            maze_drawer.forward(wall_length - (increment * 2))
            maze_drawer.backward(wall_length - (increment*2))
            maze_drawer.right(90)

            # door
            maze_drawer.forward(rand.randint(0, wall_length - (increment * 2)))
            maze_drawer.penup()
            maze_drawer.forward(door_start)
            maze_drawer.pendown()

            # draw the rest of the wall
            maze_drawer.forward(wall_length - door_start - (increment * 2) - barrier_start)

    else:
        maze_drawer.forward(wall_length)


        # turn maze_drawer left for next wall
        maze_drawer.left(90)


maze_drawer.hideturtle()

# create screen and make it persist
wn = trtl.Screen()
wn.mainloop()