import turtle as t
import random

WIDTH = 500
HEIGHT = 500
DELAY = 120
GRID_SIZE = 20

score = 0
snake = []
snake_dir = "up"
food_position = (0, 0)
game_running = True

screen = t.Screen()
screen.setup(WIDTH, HEIGHT)
screen.title("Snake Game")
screen.bgcolor("lightgrey")
screen.tracer(0)

head = t.Turtle()
head.shape("circle")
head.color("green")
head.shapesize(0.9)
head.penup()
head.speed(0)

body_parts = []

food = t.Turtle()
food.shape("circle")
food.color("red")
food.penup()
food.speed(0)

eyes = []

for _ in range(2):
    eye = t.Turtle()
    eye.shape("circle")
    eye.color("black")
    eye.shapesize(0.16)
    eye.penup()
    eye.speed(0)
    eyes.append(eye)

writer = t.Turtle()
writer.hideturtle()
writer.penup()
writer.color("black")


def get_random_food_position():
    while True:
        x = random.randrange(-220, 221, GRID_SIZE)
        y = random.randrange(-220, 221, GRID_SIZE)

        if [x, y] not in snake:
            return (x, y)


def update_score():
    writer.clear()
    writer.goto(-220, 210)
    writer.write(
        f"Score: {score}",
        align="left",
        font=("Arial", 14, "bold")
    )


def update_face():
    x, y = snake[-1]

    if snake_dir == "up":
        eyes[0].goto(x - 5, y + 5)
        eyes[1].goto(x + 5, y + 5)

    elif snake_dir == "down":
        eyes[0].goto(x - 5, y - 5)
        eyes[1].goto(x + 5, y - 5)

    elif snake_dir == "left":
        eyes[0].goto(x - 5, y + 5)
        eyes[1].goto(x - 5, y - 5)

    elif snake_dir == "right":
        eyes[0].goto(x + 5, y + 5)
        eyes[1].goto(x + 5, y - 5)


def draw_snake():
    head.goto(snake[-1][0], snake[-1][1])

    for i, segment in enumerate(snake[:-1]):
        if i >= len(body_parts):
            part = t.Turtle()
            part.shape("circle")
            part.color("green")
            part.shapesize(0.85)
            part.penup()
            part.speed(0)
            body_parts.append(part)

        body_parts[i].goto(segment[0], segment[1])
        body_parts[i].showturtle()

    for part in body_parts[len(snake) - 1:]:
        part.hideturtle()

    update_face()


def reset():
    global snake, snake_dir, score, food_position, game_running

    snake = [[0, -40], [0, -20], [0, 0]]
    snake_dir = "up"
    score = 0
    game_running = True

    writer.clear()

    food_position = get_random_food_position()
    food.goto(food_position)

    update_score()
    draw_snake()
    screen.update()

    move_snake()


def game_over():
    global game_running

    game_running = False
    writer.goto(0, 0)
    writer.write(
        "GAME OVER!\nPress SPACE to Restart",
        align="center",
        font=("Arial", 16, "bold")
    )
    screen.update()


def move_snake():
    global snake, score, food_position

    if not game_running:
        return

    new_head = snake[-1].copy()
    dx, dy = {
        "up": (0, 20),
        "down": (0, -20),
        "left": (-20, 0),
        "right": (20, 0)
    }[snake_dir]

    new_head[0] += dx
    new_head[1] += dy

    if new_head[0] > 240:
        new_head[0] = -240
    elif new_head[0] < -240:
        new_head[0] = 240

    if new_head[1] > 240:
        new_head[1] = -240
    elif new_head[1] < -240:
        new_head[1] = 240

    eating_food = new_head == list(food_position)
    body = snake if eating_food else snake[1:]

    if new_head in body:
        game_over()
        return

    snake.append(new_head)

    if eating_food:
        score += 10
        food_position = get_random_food_position()
        food.goto(food_position)
        update_score()
    else:
        snake.pop(0)

    draw_snake()
    screen.update()

    screen.ontimer(move_snake, DELAY)


def go_up():
    global snake_dir
    if snake_dir != "down":
        snake_dir = "up"


def go_down():
    global snake_dir
    if snake_dir != "up":
        snake_dir = "down"


def go_left():
    global snake_dir
    if snake_dir != "right":
        snake_dir = "left"


def go_right():
    global snake_dir
    if snake_dir != "left":
        snake_dir = "right"


def restart_game():
    if not game_running:
        reset()


screen.listen()
screen.onkey(go_up, "Up")
screen.onkey(go_down, "Down")
screen.onkey(go_left, "Left")
screen.onkey(go_right, "Right")
screen.onkey(restart_game, "space")

print("Snake Game Started!")

reset()
screen.mainloop()
