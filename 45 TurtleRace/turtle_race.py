"""Turtle Race: predict a winner or simply watch the race."""
import turtle
import random

COLORS = ['red', 'orange', 'gold', 'green', 'blue', 'purple']
START, FINISH = -320, 300
LANES = [150, 90, 30, -30, -90, -150]


def choose_winner(crossings):
    # Compare the fraction of a frame needed to cross the finish.
    return min(crossings, key=lambda item: item[0])[1]


class TurtleRace:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.setup(900, 650)
        self.screen.title('Turtle Race | Python Game')
        self.screen.bgcolor('#e8f5e9')
        self.screen.tracer(0)
        self.pen = turtle.Turtle(visible=False)
        self.pen.penup()
        self.message = turtle.Turtle(visible=False)
        self.message.penup()
        self.racers = []
        self.running = False
        self.rounds = self.predictions = self.correct = 0
        self.prediction = ''
        self.draw_track()
        for color, y in zip(COLORS, LANES):
            racer = turtle.Turtle('turtle')
            racer.color(color)
            racer.penup()
            racer.shapesize(1.5, 1.5)
            racer.goto(START, y)
            self.racers.append(racer)
        self.screen.onkey(self.start, 'space')
        self.screen.onkey(self.screen.bye, 'q')
        self.screen.listen()
        self.show_message('Press SPACE to predict or watch the race!')

    def write(self, x, y, text, size=12, align='center', color='#18352c'):
        self.pen.goto(x, y)
        self.pen.color(color)
        self.pen.write(text, align=align, font=('Arial', size, 'bold'))

    def line(self, x1, y1, x2, y2, color, width=1):
        self.pen.goto(x1, y1)
        self.pen.color(color)
        self.pen.pensize(width)
        self.pen.pendown()
        self.pen.goto(x2, y2)
        self.pen.penup()

    def draw_track(self):
        self.write(0, 255, 'TURTLE RACE', 30)
        self.write(0, 225, 'Pick a color. Watch the race. Discover the winner.', 13)
        self.write(START, 190, 'START')
        self.write(FINISH, 190, 'FINISH')
        for y in range(-180, 181, 60):
            self.line(-400, y, 350, y, '#a5b9aa')
        self.line(START, -180, START, 180, '#607d6b', 2)
        for y in range(-180, 180, 15):
            for col in range(2):
                x = FINISH + col * 15
                self.pen.goto(x, y)
                shade = 'black' if (y // 15 + col) % 2 == 0 else 'white'
                self.pen.color(shade)
                self.pen.begin_fill()
                self.pen.pendown()
                for _ in range(4):
                    self.pen.forward(15)
                    self.pen.left(90)
                self.pen.end_fill()
                self.pen.penup()
        for color, y in zip(COLORS, LANES):
            self.write(-395, y-7, color.title(), 11, 'left')
        self.write(0, -290, 'SPACE: new race     |     Q: quit', 12)

    def show_message(self, text):
        self.message.clear()
        self.message.color('#18352c')
        self.message.goto(0, -225)
        self.message.write(text, align='center', font=('Arial', 15, 'bold'))
        self.message.goto(0, -255)
        self.message.write(f'Races: {self.rounds}    Predictions: {self.predictions}    Correct: {self.correct}',
                           align='center', font=('Arial', 12, 'normal'))
        self.screen.update()

    def start(self):
        if self.running:
            return
        self.running = True
        while True:
            answer = self.screen.textinput('Predict the winner',
                'Choose red, orange, gold, green, blue or purple.\nLeave blank or press Cancel to just watch.')
            self.prediction = (answer or '').strip().lower()
            if self.prediction in COLORS or not self.prediction:
                break
        for racer, y in zip(self.racers, LANES):
            racer.goto(START, y)
        self.show_message('Prediction: ' + self.prediction.title() if self.prediction else 'Watch mode: race in progress!')
        self.screen.listen()
        self.screen.ontimer(self.step, 40)

    def step(self):
        crossings = []
        for racer, color in zip(self.racers, COLORS):
            old_x = racer.xcor()
            distance = random.randint(1, 18)
            racer.forward(distance)
            if racer.xcor() >= FINISH:
                crossings.append(((FINISH - old_x) / distance, color))
        self.screen.update()
        if crossings:
            self.finish(choose_winner(crossings))
        else:
            self.screen.ontimer(self.step, 40)

    def finish(self, winner):
        self.rounds += 1
        text = f'{winner.title()} turtle wins!'
        if self.prediction:
            self.predictions += 1
            if self.prediction == winner:
                self.correct += 1
                text += ' Correct prediction!'
            else:
                text += ' Better luck next time!'
        self.running = False
        self.show_message(text)


if __name__ == '__main__':
    try:
        game = TurtleRace()
        game.screen.mainloop()
    except turtle.Terminator:
        pass
