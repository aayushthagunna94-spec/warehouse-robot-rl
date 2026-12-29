from maps import grid1, grid2
from agent import memory, memory_backup, Qlearning, epsilon_greedy, greedy, softmax, clean_memory

def recovery_game(points_list):
    i = 0
    j = 10
    while j <= len(points_list):
        total = sum(points_list[i:j])
        avg = total/10
        if avg > -5:
            break
        i += 1
        j += 1
    return j

def avg_recovery(algorithm):
    recovery = []
    for i in range(100):
        algorithm1 = Qlearning(algorithm, grid1, 500, 0.5)
        algorithm2 = Qlearning(algorithm, grid2, 500, 0.5)
        game = recovery_game(algorithm2)
        recovery.append(game)
        clean_memory()
    return sum(recovery)/100

with open("recovery_time.txt", "w") as file:
    file.write("Recovery Times: \n")
    file.write(f"epsilon-greedy = {avg_recovery(epsilon_greedy)}\n")
    file.write(f"Greedy = {avg_recovery(greedy)}\n")
    file.write(f"Softmax = {avg_recovery(softmax)}\n")



