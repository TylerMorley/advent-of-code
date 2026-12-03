# usr/bin/env python

def getInput(filename):
    with open(filename) as f:
        return [x.strip() for x in list(f)]

def getRowAndColumn(tree_map, location):
    x,y = location
    row = tree_map[y][x+1:]
    tree_map_columns = [''.join(x) for x in zip(*tree_map)]
    column = tree_map_columns[x][y+1:]

    return [row, column]

def getIntersection(row, column):
    common_trees = []
    index_range = min(len(row), len(column))
    for i in range(index_range):
        if row[i] == column[i] == '#':
            common_trees.append(i+1)

    return common_trees

def isSquare(tree_map, origin, distance):
    x,y = [n + distance for n in origin]
    return tree_map[y][x] == '#'

def countSquares(tree_map, location):
    num_squares = 0
    row, column = getRowAndColumn(tree_map, location)
    distances = getIntersection(row, column)
    for dist in distances:
        if isSquare(tree_map, location, dist):
            num_squares += 1

    return num_squares

def countAllSquares(tree_map):
    num_squares = 0
    
    for j in range(len(tree_map)): #Could trim off last row and last column
        for i in range(len(tree_map[0])):
            if tree_map[j][i] == '#':
                location = [i,j]
                num_squares += countSquares(tree_map, location)

    return num_squares

if __name__ == '__main__':
    filename = 'input03.txt'
    tree_map = getInput(filename)
    num_squares = countAllSquares(tree_map)
    print(f'Part 1: {num_squares}') # 818 too high
