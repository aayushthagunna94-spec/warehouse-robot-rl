from maps import grid1, grid2, visual1, visual2, visual_generator, printer
from agent import memory, memory_backup, memory_cell, new_memory_cell, order, step, explain_epsilon_greedy, Qlearning, epsilon_greedy
import copy


def file_writer(filename, visual):
    with open(f"{filename}.txt", "w") as file:
        file.write("Starting state: \n")
        file.write(printer(visual))

def game(algorithm, grid, filename, visual):
    A = 1
    position = [0,0]
    i = 1
    crash = []
    while True:
        moves = ["up", "down", "left", "right"]
        
        move, reason = algorithm(position, crash)
        up = memory_cell(position)[0]
        down = memory_cell(position)[1]
        left = memory_cell(position)[2]
        right = memory_cell(position)[3]
        new_position, points_gained = step(position, move, grid)
        for place, direction in crash:
                    if place == new_position:
                        moves.remove(direction)
        max_unblocked = max(moves, key= lambda m: new_memory_cell(new_position)[order[m]])
        memory_cell(position)[order[move]] = memory_cell(position)[order[move]] + A*(points_gained + new_memory_cell(new_position)[order[max_unblocked]] - memory_cell(position)[order[move]])
        with open(f"{filename}.txt", "a") as file:
            file.write(f"performing move {i}\n")
            file.write(f"Current position: {position}\n")
            file.write(f"retrieving memory for scores of different moves: up({up}), down({down}), left({left}), right({right})\n")
            file.write(f"choosen move: {move}\n")
            file.write(f"reason: {reason}\n")
            if points_gained == -1:
                file.write(f"landed on an empty position, new position: {new_position}\n")
            elif points_gained == -10:
                file.write(f"crashed onto something, new position: {new_position}\n")
                crash.append((position, move))
                file.write(f"Noted down this specific move as to not crash here again\n")
            else:
                file.write(f"Reached the package\n")
                file.write(f"final state: \n")
                file.write(printer(visual_generator(visual, position, new_position)))
                break
            file.write(f"Changed memory taking this experience into account\n")
            file.write(f"New scores in memory for differnt moves in position{position}: up({memory_cell(position)[0]}), down({memory_cell(position)[1]}), left({memory_cell(position)[2]}), right({memory_cell(position)[3]})\n")
            file.write(f"new state: \n")
            file.write(printer(visual_generator(visual, position, new_position)))
        position = new_position.copy()
        i+=1

training = Qlearning(epsilon_greedy, grid1, 500, 0.5)
trained_memory = copy.deepcopy(memory)

file_writer("explain_grid1", visual1)
game(explain_epsilon_greedy, grid1, "explain_grid1", visual1)

memory = copy.deepcopy(trained_memory)

file_writer("explain_grid2", visual2)
game(explain_epsilon_greedy, grid2, "explain_grid2", visual2)


                






