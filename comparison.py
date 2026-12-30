from agent import step, Qlearning, memory_cell, new_memory_cell, order, clean_memory, epsilon_greedy
from maps import grid1, grid2

def deploy(grid, algorithm, A, step_cost):    
    position = [0, 0]
    count = 0
    while True:
        count += 1
        move = algorithm(position)
        new_position, points_gained = step(position, move, grid, step_cost)
        memory_cell(position)[order[move]] = memory_cell(position)[order[move]] + A*(points_gained + max(new_memory_cell(new_position)) - memory_cell(position)[order[move]])
        if points_gained == 10:
            break
        if count > 999:
            break
        position = new_position.copy()
    return count

def avg_success(grid, algorithm, A, step_cost, n, training = "on"):
    success_list = []
    for _ in range(n):
        if training == "on":
            Qlearning(algorithm, grid1, 500, 0.5)
        success = deploy(grid, algorithm, A, step_cost)
        success_list.append(success)
        clean_memory()
    return sum(success_list)/n

blank = avg_success(grid2, epsilon_greedy, 1, 1, 100, "off")
trained1 = avg_success(grid2, epsilon_greedy, 0.2, 1, 100)
trained2 = avg_success(grid2, epsilon_greedy, 0.5, 1, 100)
trained3 = avg_success(grid2, epsilon_greedy, 1, 1, 100)

blank2 = avg_success(grid2, epsilon_greedy, 1, 5, 100, "off")
trained4 = avg_success(grid2, epsilon_greedy, 0.2, 5, 100)
trained5 = avg_success(grid2, epsilon_greedy, 0.5, 5, 100)
trained6 = avg_success(grid2, epsilon_greedy, 1, 5, 100)

blank3 = avg_success(grid2, epsilon_greedy, 1, 7, 100, "off")
trained7 = avg_success(grid2, epsilon_greedy, 0.2, 7, 100)
trained8 = avg_success(grid2, epsilon_greedy, 0.5, 7, 100)
trained9 = avg_success(grid2, epsilon_greedy, 1, 7, 100)

blank4 = avg_success(grid2, epsilon_greedy, 1, 9, 100, "off")
trained10 = avg_success(grid2, epsilon_greedy, 0.2, 9, 100)
trained11 = avg_success(grid2, epsilon_greedy, 0.5, 9, 100)
trained12 = avg_success(grid2, epsilon_greedy, 1, 9, 100)


with open("comparison_results.txt", "w") as file:
    file.write("Average steps needed to solve the second grid for different parameters: \n\n")
    file.write("COST OF ONE STEP: -1\n")
    file.write(f"blank memory = {blank}\n")
    file.write(f"trained memory with learning rate 0.2 = {trained1}\n")
    file.write(f"trained memory with learning rate 0.5 = {trained2}\n")
    file.write(f"trained memory with learning rate 1 = {trained3}\n\n")
    file.write(f"COST OF ONE STEP: -5\n")
    file.write(f"blank memory = {blank2}\n")
    file.write(f"trained memory with learning rate 0.2 = {trained4}\n")
    file.write(f"trained memory with learning rate 0.5 = {trained5}\n")
    file.write(f"trained memory with learning rate 1 = {trained6}\n\n")
    file.write(f"COST OF ONE STEP: -7\n")
    file.write(f"blank memory = {blank3}\n")
    file.write(f"trained memory with learning rate 0.2 = {trained7}\n")
    file.write(f"trained memory with learning rate 0.5 = {trained8}\n")
    file.write(f"trained memory with learning rate 1 = {trained9}\n\n")
    file.write(f"COST OF ONE STEP: -9\n")
    file.write(f"blank memory = {blank4}\n")
    file.write(f"trained memory with learning rate 0.2 = {trained10}\n")
    file.write(f"trained memory with learning rate 0.5 = {trained11}\n")
    file.write(f"trained memory with learning rate 1 = {trained12}\n")