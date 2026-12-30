import random
import math
import copy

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

order = {"up": 0,
         "down": 1,
         "left": 2,
         "right": 3,
         0: "up",
         1: "down",
         2: "left",
         3: "right"}

moves = {"up": (-1, 0),
         "down": (1, 0),
         "left": (0, -1),
         "right": (0, 1)}

def memory_cell(position):
    return memory[position[0]][position[1]]

def new_memory_cell(new_position): 
    return memory[new_position[0]][new_position[1]]

def step(position, move, map, a = 1):
    new_position = [0, 0]
    new_position[0] = position[0] + moves[move][0]
    new_position[1] = position[1] + moves[move][1]
    points_gained = 0
    if new_position[0] not in [0, 1, 2, 3, 4] or new_position[1] not in [0, 1, 2, 3, 4]:
        return position, -10
    elif map[new_position[0]][new_position[1]] == ".":
        points_gained -= a
    elif map[new_position[0]][new_position[1]] == "X":
        points_gained -= 10
    else:
        points_gained += 10
    if points_gained == -10:
        new_position = position.copy()
    return new_position, points_gained

def Qlearning(algorithm, grid, n, A):
    point_list = []
    for _ in range(n):    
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

def explain_epsilon_greedy(position, crash, epsilon = 0.10):
    moves = ["up", "down", "left", "right"]
    for place, move in crash:
            if place == position:
                moves.remove(move)
    if random.random() < epsilon:
        move = random.choice(moves)
        reason = "Randomly exploring possibilities"
    else:
        move = max(moves, key= lambda m: memory_cell(position)[order[m]])
        reason = "Choosing the available move with the highest score in memory"
    return move, reason

def clean_memory():
    global memory
    memory = copy.deepcopy(memory_backup)