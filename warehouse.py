import sys
grid = [["R", ".", ".", ".", "."], 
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
        return new_position, -10
    if grid[new_position[0]][new_position[1]] == ".":
        points_gained -= 1
    elif grid[new_position[0]][new_position[1]] == "X":
        points_gained -= 10
    else:
        points_gained += 10
    return new_position, points_gained

position = [0, 0]
points = 0
for i in range(100):
    old_position = position.copy()
    play = input("make your move: ")
    if play == "exit":
        sys.exit()
    if play in moves:
        new_position, points_gained = step(position, play)
        if points_gained == -1:
            position = new_position.copy()
            grid[position[0]][position[1]] = "R"
            grid[old_position[0]][old_position[1]] = "."
            printer(grid)
        elif points_gained == -10:
            printer(grid)
            print("You crashed into an obstacle")
        elif points_gained == 10:
            points += 0
            moves_left = 99 - i
            grid[position[0]][position[1]] = "R"
            grid[old_position[0]][old_position[1]] = "."
            printer(grid)
            print("Package reached!!")
            print(f"Total points: {points}")
            print(f"Total moves left: {moves_left}")
            sys.exit()
        print(f"Total moves left: {99 - i}")
        points += points_gained
    else:
        print("Invalid command")

print("You ran out of moves")


    


    
    



        