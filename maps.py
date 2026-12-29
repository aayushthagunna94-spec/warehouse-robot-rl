grid1 = [[".", ".", ".", ".", "."], 
       [".", "X", "X", ".", "."],
       [".", ".", ".", ".", "."],
       ["X", ".", ".", "X", "X"],
       [".", "X", ".", ".", "P"]]

grid2 = [[".", ".", ".", ".", "."], 
        [".", ".", ".", ".", "."],
        [".", "X", "X", ".", "."],
        ["X", ".", ".", ".", "X"],
        [".", "X", "X", ".", "P"]]

visual1 = [["R", ".", ".", ".", "."], 
       [".", "X", "X", ".", "."],
       [".", ".", ".", ".", "."],
       ["X", ".", ".", "X", "X"],
       [".", "X", ".", ".", "P"]]

visual2 = [["R", ".", ".", ".", "."], 
         [".", ".", ".", ".", "."],
         [".", "X", "X", ".", "."],
         ["X", ".", ".", ".", "X"],
         [".", "X", "X", ".", "P"]]

def visual_generator(visual, position, new_position):
    visual[position[0]][position[1]] = "."
    visual[new_position[0]][new_position[1]] = "R"
    return visual

def printer(grid):
    output = ""
    for row in grid:
        for cell in row:
            output += cell
        output += "\n"
    return output