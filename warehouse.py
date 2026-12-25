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

position = [0, 0]
while True:
    old_position = position.copy()
    move = input("move: ")
    if move == "up":
        if position[0] == 0:
            print("invalid move")
            continue
        else:
            position[0] -= 1
    elif move == "down":
        if position[0] == 4:
            print("invalid move")
            continue
        else:
            position[0] += 1
    elif move == "right":
        if position[1] == 4:
            print("invalid move")
            continue
        else:
            position[1] +=1
    elif move == "left":
        if position[1] == 0:
            print("invalid move")
            continue
        else:
            position[1] -= 1
    elif move == "stop":
        break
    else:
        print("invalid command")
        continue
    if grid[position[0]][position[1]] == "X":
        print("Game Over!!, you striked with X")
        break
    elif grid[position[0]][position[1]] == "P":
        print("Congratulations!!, You Win!!")
        break
    grid[position[0]][position[1]] = "R"
    grid[old_position[0]][old_position[1]] = "."
    printer(grid)

    
    
    


    
            
