from agent import moves, step
from maps import visual1, visual2, printer
import sys

assignment = {"visual1": visual1,
              "visual2": visual2}

def game_engine():
    while True:
        visual = input("Which map would you like to play in? ")
        if visual != "visual1" and visual != "visual2":
            print("That map doesnt exist")
        elif visual == "exit":
            sys.exit()
        else:
            visual = assignment[visual]
            break
    print(printer(visual))
    position = [0, 0]
    points = 0
    i = 0
    while i < 100:
        old_position = position.copy()
        play = input("make your move: ")
        if play == "exit":
            sys.exit()
        if play in moves:
            i += 1
            new_position, points_gained = step(position, play, visual)
            if points_gained == -1:
                position = new_position.copy()
                visual[position[0]][position[1]] = "R"
                visual[old_position[0]][old_position[1]] = "."
                print(printer(visual))
            elif points_gained == -10:
                print(printer(visual))
                print("You crashed into an obstacle")
            elif points_gained == 10:
                points += 10
                visual[new_position[0]][new_position[1]] = "R"
                visual[old_position[0]][old_position[1]] = "."
                print(printer(visual))
                print("Package reached!!")
                print(f"Total points: {points}")
                print(f"Total moves left: {100 - i}")
                sys.exit()
            print(f"Total moves left: {100 - i}")
            points += points_gained
        else:
            print("Invalid command")
    print("You ran out of moves")

game_engine()


    


    
    



        