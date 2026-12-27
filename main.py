import turtle
import random

#global variables
app_started = True
game_started = False
game_over = False
round_start = False
round_over = False
in_round_wins = 0
user_turtle = None
villain_turtle = None
choices = []
counter = 3
curr_round = 0
round_ques = 0
prev_answer = ""

# general screen setup
s = turtle.Screen()
s.setup(width=1100, height=700, starty=20)
screen_edge_w = (s.window_width() // 2) - 100
screen_edge_h = (s.window_height() // 2) - 100
s.bgcolor("grey")

# my drawing turtle
turtle.hideturtle()
turtle.addshape("me.gif")
me = turtle.Turtle()
me.shape("me.gif")
me.speed(40)

# general text setup
text = turtle.Turtle()
text.penup()
text.hideturtle()

y_n = turtle.Turtle()
y_n.penup()
y_n.hideturtle()

def draw_diamond(col):
    me.pencolor("black")
    me.fillcolor(col)
    me.pendown()
    me.begin_fill()
    me.right(56)
    me.forward(50)
    me.right(68)
    me.forward(50)
    me.right(112)
    me.forward(50)
    me.right(68)
    me.forward(50)
    me.right(56)
    me.end_fill()
    me.penup()

def draw_background(col):
    turtle.tracer(False)
    me.clear()
    me.penup()
    me.home()
    if col == "purple":
        bgcol = "indigo"
    elif col == "crimson":
        bgcol = "maroon"
    else:
        bgcol = "dark" + col
    s.bgcolor(bgcol)
    me.penup()
    me.right(90)
    me.forward(screen_edge_h + 30)
    me.right(90)
    me.forward(screen_edge_w + 30)
    height = (screen_edge_h * 2) // 65 + 2
    width = (screen_edge_w * 2) // 55 + 2
    x,y = me.pos()
    for i in range(height):
        for j in range(width):
            draw_diamond(col)
            me.backward(55)
        me.goto(x,y)
        me.right(90)
        me.forward(65)
        me.left(90)
        x, y = me.pos()
    me.goto(x,y)
    me.hideturtle()
    s.update()
    turtle.tracer(True)
    
def draw_star(c):
    me.pencolor("gold")
    me.speed(3)
    x, y = me.pos()
    for i in range(1):
        me.fillcolor(c)
        m, n = 0, 0
        ssz = 35
        me.goto(m,n)
        me.setheading(0)
        me.pendown()
        me.begin_fill()
        me.right(72)
        me.forward(ssz)
        me.left(72)
        me.forward(ssz)
        me.right(144)
        me.forward(ssz)
        me.left(72)
        me.forward(ssz)
        me.right(144)
        me.forward(ssz)
        me.left(72)
        me.forward(ssz)
        me.right(144)
        me.forward(ssz)
        me.left(72)
        me.forward(ssz)
        me.right(144)
        me.forward(ssz)
        me.left(72)
        me.forward(ssz)
        me.end_fill()
        me.penup()
    me.goto(x,y)
    me.speed(0)

def clear_screen():
    text.clear()
    y_n.clear()
    me.hideturtle()
    for user_t in user_turtles:
        user_t.hideturtle()
    for villain_t in villain_turtles:
        villain_t.hideturtle()
    #me.clear()

def read_file(filename):
    f = open(filename)
    data = f.read()
    #print(data)
    text.goto(0, -100)
    text.pencolor("white")
    text.write(data, align="center", font=("Arial", 20, "bold"))
    f.close()
    # might use return instead

def read_story(storyname):
    story = open(storyname)
    content = story.readlines()
    #print(content) 
    print()
    all_sections = []
    all_questions = []
    all_options = []
    for line in content:
        if line[0] == "<":
            section = line
            #print(section)
            all_sections.append(section)
        elif line.endswith("_\n"):
            #line.strip().endswith("_")
            question = line
            #print(question)
            all_questions.append(question)
        #might get the one that has the "---" separate
        elif ";" in line:
            option = line
            opt_dict = {}
            #print(option)
            opt_list = option.split(";")
            k = 1
            for opt in opt_list:
                if opt.startswith(("1", " 2", " 3")):
                    opt_dict[k] = opt.strip()
                    k += 1
            all_options.append(opt_dict)
            #print(opt_list)   
    # print(all_options)
    # print(len(all_options))
    return all_sections, all_questions, all_options
    story.close()

def random_option():
    rand_opt = random.randint(1, 3)
    return rand_opt

def text_bg():
    text.setheading(0)
    text.penup()
    text.goto(-450, -95)
    text.pencolor("gold")
    text.fillcolor("wheat")
    text.pendown()
    text.begin_fill()
    text.forward(900)
    text.left(90)
    text.forward(300)
    text.left(90)
    text.forward(900)
    text.left(90)
    text.forward(300)
    text.end_fill()
    text.penup()

def celebrate(t):
    t.speed(4)
    for z in range(2):
        t.sety(t.ycor() - 50)
        t.sety(t.ycor() + 50)
    t.speed(0)

def display_story(o2, o9): 
    global choices
    turtle.tracer(False)
    text.clear()
    text_bg()
    story_file = user_turtle.shape().replace(".gif", ".txt")
    all_secs, all_ques, all_ops = read_story(story_file)
    text.goto(0, 115)
    text.pencolor("black")
    text.write(all_secs[o2], align="center", font=("Arial", 20, "bold"))
    new_ques = all_ques[o9].replace("---", prev_answer[2:])
    text.goto(0, 15)
    text.write(new_ques, align="center", font=("Arial", 20, "bold"))
    x_pos = [-200, 0, 200]
    choices = list(all_ops[o9].values())

    for i in range(3):
        text.goto(x_pos[i], -55)
        text.write(choices[i], align="center", font=("Arial", 20, "bold")) 

    bring_to_front()
    s.update()
    turtle.tracer(True)

def option_pressed(x,y):
    global round_start

    if game_started and -65 <= y <= -15 and round_start:
        if -280 <= x <= -120:
            choice = 1
        elif -80 <= x <= 80:
            choice = 2
        elif 120 <= x <= 280:
            choice = 3
        else:
            return 
        #print("Player chose:", choice)
        handle_choice(choice)

def handle_choice(choice_f):
    global in_round_wins
    global round_start
    global counter
    global choices 
    global curr_round 
    global round_ques
    global prev_answer

    rand_opt = random_option()
    prev_answer = choices[rand_opt - 1]
    #print(rand_opt)
    
    if not round_start or counter <= 0:
        return
    
    if choice_f == rand_opt:
        y_n.clear()
        y_n.goto(0, -85)
        y_n.write("Yes! right", align="center", font=("Arial", 20, "bold"))
        in_round_wins += 1
        celebrate(user_turtle)
    elif choice_f != rand_opt:
        y_n.clear()
        y_n.goto(0, -85)
        y_n.write(f"WRONG! {choices[rand_opt -1]} is correct", align="center", font=("Arial", 20, "bold"))
        in_round_wins += 0
        celebrate(villain_turtle)
    
    counter -= 1
    round_ques += 1
    if counter > 0:
        round_start = False
        s.ontimer(next_ques, 1200)
    else:
        round_start = False
        s.ontimer(end_round, 1200)
    s.update()

def next_ques():
    if not game_started:
        return
        
    global round_start
    global villain_turtle
    round_start = True
    me.clear()
    gbg.showturtle()

    villain_turtle.hideturtle()
    villain_turtle = villain_turtles[curr_round]
    villain_turtle.goto(screen_edge_w - 200, -screen_edge_h+ 100)
    villain_turtle.showturtle()

    y_n.clear()
    display_story(curr_round, round_ques)

def end_round():
    if not game_started:
        return

    global curr_round
    global counter
    global in_round_wins
    global villain_turtle
    global game_over
    global round_ques

    if curr_round == 2:
        needed_wins = 3
    else:
        needed_wins = 2


    if in_round_wins >= needed_wins:
        win_screen()
        curr_round += 1

        if curr_round < 3:
           
            if curr_round == 2:
                counter = 4
            else:
                counter = 3
            in_round_wins = 0
            s.ontimer(next_ques, 2000)
        else:
            game_over = True
            final_win_lose_screen("won", "green")
    else:
        if curr_round == 2:
            final_win_lose_screen("lost", "crimson")
        else:
            lose_screen()
        curr_round = 0
        round_ques = 0
        counter = 3
        in_round_wins = 0
    

        s.ontimer(next_ques, 2000)

    s.update()

def win_screen():
    text.clear()
    y_n.clear()
    gbg.hideturtle()
    draw_background("blue")
    bring_to_front()
    text.goto(0, 40)
    text.pencolor("yellow")
    text.write(f"You won Round {curr_round + 1}! ({in_round_wins}/3)", align="center", font=("Arial", 30, "bold"))

def lose_screen():
    text.clear()
    y_n.clear()
    gbg.hideturtle()
    draw_background("crimson")
    bring_to_front()
    text.goto(0, 40)
    text.pencolor("yellow")
    text.write(f"You lost Round {curr_round + 1} ({in_round_wins}/3)", align="center", font=("Arial", 30, "bold"))

def final_win_lose_screen(status, colour):
    text.clear()
    y_n.clear()
    gbg.hideturtle()
    text.goto(0, 40)
    text.pencolor("yellow")
    if status == "won":
        draw_background(colour)
        bring_to_front()
        text.write(f"You {status} the game! ({in_round_wins}/4)", align="center", font=("Arial", 30, "bold"))
        draw_star("gold")
    else:
        draw_background(colour)
        bring_to_front()
        text.write(f"You {status} the game ({in_round_wins}/4)", align="center", font=("Arial", 30, "bold"))

def bring_to_front():
    canvas = s.getcanvas()
    if user_turtle:
        canvas.tag_raise(user_turtle.turtle._item)
    if villain_turtle:
        canvas.tag_raise(villain_turtle.turtle._item)
    canvas.tag_raise(home.turtle._item)
    for user_t in user_turtles:
        canvas.tag_raise(user_t.turtle._item)
    for villain_t in villain_turtles:
        canvas.tag_raise(villain_t.turtle._item)

def home_screen(x=0, y=0):
    global app_started
    global game_started
    global round_start

    app_started = True
    game_started = False 
    round_start = False

    home.hideturtle()
    gbg.hideturtle()
    clear_screen()
    draw_background("purple")
    bring_to_front()

    text.goto(0, screen_edge_h-100)
    text.pencolor("cyan")
    text.write("Lucky Life of Pets", align="center", font=("Courier", 60, "bold"))
    # text.pencolor("cyan")
    a, b = 0, 0
    for ops in home_ops:
        text.goto(a-270, b-150)
        if ops == "PLAY":
            text.write(ops, align="center", font=("Courier", 60, "bold"))
        else:
            text.write(ops, align="center", font=("Courier", 30, "bold"))
        a += 250

    s.listen()
    s.onclick(home_op_press)

def home_op_press(x,y):
    global app_started
    if app_started and (-200 < y < -80):
        app_started = False
        text.clear()
        home.showturtle()
        if x < -145:
            read_file("instructions.txt")
        elif x > 105:
            read_file("info.txt")
        else:
            game_menu() 


def game_menu():
    global game_started
    global game_over

    game_over = False
    game_started = False
    text.goto(0, 150)
    text.pencolor("cyan")
    text.write("Select your character", align="center", font=("Arial", 60, "bold"))
    c, d = 0,0
    for user_t in user_turtles:
        user_t.goto(c-340,d-100) #c-260, d-100, c+=130
        user_t.showturtle()
        c += 170


def user_turtle_pressed(x, y):
    #print("clicked!", x,y)
    global game_started
    global user_turtle
    global villain_turtle
    global round_start
    global in_round_wins 
    global choices
    global counter 
    global curr_round 
    global round_ques 

    if game_started == True:
        return
    

    if x < -255: #-195
        user_turtle = user_turtles[0]
    elif x < - 85: #-65
        user_turtle = user_turtles[1]
    elif x < 85: #65
        user_turtle = user_turtles[2]
    elif x < 255: #195
        user_turtle = user_turtles[3]
    else:
        user_turtle = user_turtles[4]

    villain_turtle = villain_turtles[0]

    clear_screen()
    me.clear()
    gbg.showturtle()

    user_turtle.goto(-screen_edge_w + 200, -screen_edge_h+ 100)
    villain_turtle.goto(screen_edge_w - 200, -screen_edge_h+ 100)
    user_turtle.showturtle()
    villain_turtle.showturtle()

    #display_story should be somewhere here
    in_round_wins = 0 
    counter = 3
    curr_round = 0
    round_ques = 0
    round_start = True
    display_story(curr_round, round_ques)
    s.onclick(option_pressed)

    game_started = True
    s.update()


turtle.tracer(False)
draw_background("purple")
#print(s.window_width(), s.window_height())
#turtle setups
turtle.addshape("gamebg.gif")
gbg = turtle.Turtle()
gbg.penup()
gbg.shape("gamebg.gif")
gbg.hideturtle()

user_gifs = ["abu3.gif", "donkey.gif", "timon.gif", "sebastian.gif", "stitch.gif"]
villain_gifs = ["mushu6.gif", "rajah.gif", "puss_in_boots.gif"]
user_turtles = []
villain_turtles = []


for gif in user_gifs:
    turtle.addshape(gif)
    user_t = turtle.Turtle()
    user_t.penup()
    user_t.shape(gif)
    user_t.hideturtle()
    user_t.onclick(user_turtle_pressed)
    user_turtles.append(user_t)

for gif in villain_gifs:
    turtle.addshape(gif)
    villain_t = turtle.Turtle()
    villain_t.penup()
    villain_t.shape(gif)
    villain_t.hideturtle()
    villain_turtles.append(villain_t)


turtle.addshape("home.gif")
home = turtle.Turtle()
home.penup()
home.shape("home.gif")
home.goto(screen_edge_w, screen_edge_h)
home.onclick(home_screen)


home_ops = ["Instruction", "PLAY", "Information"]


home_screen()
turtle.tracer(True)
turtle.mainloop()
s.mainloop()


