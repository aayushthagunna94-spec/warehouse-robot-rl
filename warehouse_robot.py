import random

grid = [[".", ".", ".", ".", "."], 
       [".", "X", "X", ".", "."],
       [".", ".", ".", ".", "."],
       ["X", ".", ".", "X", "X"],
       [".", "X", ".", ".", "P"]]

def printer(grid):
    for row in grid:
        for cell in row:
            print(f"{cell} ", end="")
        print()

printer(grid)

moves = {"up": (-1, 0),
         "down": (1, 0),
         "right": (0, 1),
         "left": (0, -1)}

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

Total_points = 0
Games_won = 0
for _ in range(1000):    
    position = [0, 0]
    points = 0
    i = 0
    while i < 100:
        move = random.choice(list(moves))
        new_position, points_gained = step(position, move)
        position = new_position.copy()
        points += points_gained
        i += 1
        if points_gained == 10:
            Games_won += 1
            break
    Total_points += points

print(f"Games won: {Games_won}")
print(f"Average points: {Total_points/1000}")


    


    
    



        