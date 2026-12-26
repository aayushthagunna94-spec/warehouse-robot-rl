import random

grid = [[".", ".", ".", ".", "."], 
       [".", "X", "X", ".", "."],
       [".", ".", ".", ".", "."],
       ["X", ".", ".", "X", "X"],
       [".", "X", ".", ".", "P"]]

memory = [[[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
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


def printer(grid):
    for row in grid:
        for cell in row:
            print(f"{cell} ", end="")
        print()

printer(grid)

moves = {"up": (-1, 0),
         "down": (1, 0),
         "left": (0, -1),
         "right": (0, 1)}

def step(position, move):
    new_position = [0, 0]
    new_position[0] = position[0] + moves[move][0]
    new_position[1] = position[1] + moves[move][1]
    points_gained = 0
    if new_position[0] not in [0, 1, 2, 3, 4] or new_position[1] not in [0, 1, 2, 3, 4]:
        return position, -10
    elif grid[new_position[0]][new_position[1]] == ".":
        points_gained -= 1
    elif grid[new_position[0]][new_position[1]] == "X":
        points_gained -= 10
    else:
        points_gained += 10
    return new_position, points_gained

A = 0.5
Total_points = 0
Games_won = 0
for _ in range(1000):    
    position = [0, 0]
    points = 0
    i = 0
    while i < 100:
        chance = random.randint(0, 9)
        if chance == 0:
            move = random.choice(list(moves))
        else:
            move = order[memory[position[0]][position[1]].index(max(memory[position[0]][position[1]]))]
        new_position, points_gained = step(position, move)
        memory[position[0]][position[1]][order[move]] = memory[position[0]][position[1]][order[move]] + A*(points_gained + max(memory[new_position[0]][new_position[1]]) - memory[position[0]][position[1]][order[move]]) 
        position = new_position.copy()
        points += points_gained
        i += 1
        if points_gained == 10:
            Games_won += 1
            break
    Total_points += points

print(f"Games won: {Games_won}")
print(f"Average points: {Total_points/1000}")
printer(memory)


    


    
    



        