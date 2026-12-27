import random
import copy
import math

grid = [[".", ".", ".", ".", "."], 
       [".", "X", "X", ".", "."],
       [".", ".", ".", ".", "."],
       ["X", ".", ".", "X", "X"],
       [".", "X", ".", ".", "P"]]

grid2 = [[".", ".", ".", ".", "."], 
       [".", ".", ".", ".", "."],
       [".", "X", "X", ".", "."],
       ["X", ".", ".", ".", "X"],
       [".", "X", "X", ".", "P"]]

memory = [[[0,0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
         [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
         [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
         [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
         [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]]

memory_backup = [[[0,0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
                [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
                [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
                [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
                [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]]

def memory_cell(position):
    return memory[position[0]][position[1]]
def new_memory_cell(new_position): 
    return memory[new_position[0]][new_position[1]]

order = {"up": 0,
         "down": 1,
         "left": 2,
         "right": 3,
         0: "up",
         1: "down",
         2: "left",
         3: "right"}


def printer(grid):
    for row in grid:
        for cell in row:
            print(f"{cell} ", end="")
        print()

moves = {"up": (-1, 0),
         "down": (1, 0),
         "left": (0, -1),
         "right": (0, 1)}

def step(position, move, map):
    new_position = [0, 0]
    new_position[0] = position[0] + moves[move][0]
    new_position[1] = position[1] + moves[move][1]
    points_gained = 0
    if new_position[0] not in [0, 1, 2, 3, 4] or new_position[1] not in [0, 1, 2, 3, 4]:
        return position, -10
    elif map[new_position[0]][new_position[1]] == ".":
        points_gained -= 1
    elif map[new_position[0]][new_position[1]] == "X":
        points_gained -= 10
    else:
        points_gained += 10
    return new_position, points_gained

def Qlearning(algorithm, grid):
    A = 0.5
    point_list = []
    for _ in range(500):    
        position = [0, 0]
        points = 0
        i = 0
        while i < 100:
            move = algorithm(position)
            new_position, points_gained = step(position, move, grid)
            memory_cell(position)[order[move]] = memory_cell(position)[order[move]] + A*(points_gained + max(new_memory_cell(new_position)) - memory_cell(position)[order[move]]) 
            position = new_position.copy()
            points += points_gained
            i += 1
            if points_gained == 10:
                break
        point_list.append(points)
    return point_list

def epsilon_greedy(position, epsilon = 0.10):
    if random.random() < epsilon:
        move = random.choice(list(moves))
    else:
        move = order[memory_cell(position).index(max(memory_cell(position)))]
    return move

def greedy(position):
    move = order[memory_cell(position).index(max(memory_cell(position)))]
    return move

def softmax(position):
    exp_cell = [math.exp(x) for x in memory_cell(position)]
    total = sum(exp_cell)
    prob = [x/total for x in exp_cell]
    move = random.choices(list(moves), weights = prob, k = 1)[0]
    return move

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
    global memory
    recovery = []
    for i in range(100):
        algorithm1 = Qlearning(algorithm, grid)
        algorithm2 = Qlearning(algorithm, grid2)
        game = recovery_game(algorithm2)
        recovery.append(game)
        memory = copy.deepcopy(memory_backup)
    return sum(recovery)/100

print (avg_recovery(epsilon_greedy), avg_recovery(greedy), avg_recovery(softmax))

