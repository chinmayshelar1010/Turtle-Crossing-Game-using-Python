from turtle import Turtle

FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
     def __init__(self):
         super().__init__()
         self.color("black")
         self.hideturtle()
         self.penup()
         self.level = 1
         self.update_score()

     def level_score(self):
         self.update_score()

     def update_score(self):
         self.clear()
         self.goto(-200,200)
         self.write(f"level={self.level}", align="left", font=FONT)

     def increase_level(self):
         self.level += 1
         self.update_score()

     def game_over(self):
         self.clear()
         self.goto(0,0)
         self.write("GAME OVER", align = "center",font = FONT)