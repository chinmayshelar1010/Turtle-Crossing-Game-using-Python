import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=500, height=500)
screen.tracer(0)

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.go_up,"Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    car_manager.create_cars()
    car_manager.move_cars()

    for car in car_manager.all_cars:
            if car.distance(player) < 20:
                scoreboard.game_over()
                game_is_on = False
            if player.the_player_is_finishline():
                player.go_to_start()
                car_manager.level_up()
                scoreboard.increase_level()




screen.exitonclick()


