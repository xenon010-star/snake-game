from tkinter import *
import random

GAME_WIDTH = 700
GAME_HEIGHT = 600
SPEED = 100
BODY_PART = 3
SPACE_SIZE = 30
SNAKE_COLOR = "#668cff"
BACKGROUND = "#ffa64d"
FOOD_COLOR = "#cc2900"
HEAD_COLOR = "#0066cc"


class Snake:
    
    def __init__(self):
        self.Body_size = BODY_PART
        self.coordinates = []
        self.squares = []

        for i in range(0, BODY_PART):
            self.coordinates.append([0,0])
        
        for x,y in self.coordinates:
            squares= canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR, tag= "snake")
            self.squares.append(squares)

class Food:
    
    def __init__(self):
        x = random.randint(0, (GAME_WIDTH // SPACE_SIZE) - 2) * SPACE_SIZE
        y = random.randint(0, (GAME_HEIGHT // SPACE_SIZE) - 2) * SPACE_SIZE

        self.coordinates = [x, y]

        canvas.create_oval(x, y, (x+SPACE_SIZE), (y+SPACE_SIZE), fill= FOOD_COLOR, tag= "food")
        


def Next_turn(snake, food):
    x,y = snake.coordinates[0]
    
    if direction == "down":
        y += SPACE_SIZE
    elif direction== "left":
        x -= SPACE_SIZE
    elif direction== "right":
        x += SPACE_SIZE
    elif direction== "up":
        y -= SPACE_SIZE

    snake.coordinates.insert(0, (x , y))

    square= canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=HEAD_COLOR)

    snake.squares.insert(0, square)

    if x == food.coordinates[0] and y == food.coordinates[1]:

        global score
        
        score += 1  
        
        label.config(text= "Score: {}".format(score))

        canvas.delete("food")

        food = Food()

    else:
        del snake.coordinates[-1]

        canvas.delete(snake.squares[-1])

        del snake.squares[-1]

    if Collision(snake):
        Game_over()
    else:
         Window.after(SPEED, Next_turn, snake, food)


def Change_direction(new_direction):
    
    global direction

    if new_direction == 'left' :
        if direction != 'right':
            direction = new_direction
    
    elif new_direction == 'right' :
        if direction != 'left':
            direction = new_direction

    elif new_direction == 'up' :
        if direction != 'down':
            direction = new_direction

    elif new_direction == 'down' :
        if direction != 'up':
            direction = new_direction

def Collision(snake):
    x,y = snake.coordinates[0]

    if x< 0 or x >= GAME_WIDTH:
        return True 
    elif y< 0 or y >= GAME_HEIGHT:
        return True 
    
    
    for body_size in snake.coordinates[1:]:
        if x == body_size[0] and y == body_size[1]:
            print("GAME OVER")
            return True

def Game_over():
    
    canvas.delete(ALL)
    canvas.create_text(canvas.winfo_width()/2, canvas.winfo_height()/2, font=('impact',50),fill= "#ff053b", text="GAME OVER",tag="gameover")

Window = Tk()
Window.title("snake eater")
Window.resizable(True, True)

score = 0
direction = "down"

label = Label(Window, text = "score: {}".format(score), font=('simple', 20) )
label.pack()

canvas = Canvas(Window, bg=BACKGROUND, height= GAME_HEIGHT, width= GAME_WIDTH)
canvas.pack()

Window.update()

WINDOW_WIDTH = Window.winfo_width()
WINDOW_HEIGHT = Window.winfo_height()
SCREEN_HEIGHT = Window.winfo_screenheight()
SCREEN_WIDTH = Window.winfo_screenwidth()

x = int((SCREEN_WIDTH/2)- (WINDOW_WIDTH/2))
y = int((SCREEN_HEIGHT/2)- (WINDOW_HEIGHT/2))
w = int(WINDOW_HEIGHT)
z = int(WINDOW_WIDTH)

Window.geometry(f"{w}x{z}+{x}+{y}")
Window.bind('<Left>', lambda event: Change_direction('left'))
Window.bind('<Right>', lambda event: Change_direction('right'))
Window.bind('<Up>', lambda event: Change_direction('up'))
Window.bind('<Down>', lambda event: Change_direction('down'))

snake = Snake()
food = Food()

Next_turn(snake, food)

Window.mainloop()