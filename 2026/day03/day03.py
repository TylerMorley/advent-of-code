# usr/bin/env python

def getInput(filename):
    with open(filename) as f:
        return [x.strip() for x in list(f)]

def getTreeLocations(tree_map):
    tree_locations = set()
    for j in range(len(tree_map)):
        for i in range(len(tree_map[0])): # could make this a list comprehension
            if tree_map[j][i] == '#':
                tree_locations.add(f'{i}-{j}')

    return tree_locations

def getRow(tree_locs, location):
    x,y = location.split('-')
    row = [n for n in tree_locs if n.split('-')[1] == y and n.split('-')[0] > x]
    return row

def checkOtherCorners(corners, tree_locs):
    corner_1, corner_2 = corners

    x1, y1 = [int(n) for n in corner_1.split('-')]
    x2, y2 = [int(n) for n in corner_2.split('-')]
    distance = x2 - x1
    
    corner_3 = str(x1) + '-' + str(y1 + distance)
    corner_4 = str(x1 + distance) + '-' + str(y1 + distance)
    if corner_3 in tree_locs and corner_4 in tree_locs:
        return True
    else:
        return False

def countSquares(tree_map, location):
    num_squares = 0
    row = getRow(tree_map, location)

    for tree in row:
        if checkOtherCorners([location, tree], tree_map):
            num_squares += 1

    return num_squares

def countAllSquares(tree_map):
    num_squares = 0

    for tree in tree_map:
        num_squares += countSquares(tree_map, tree)

    return num_squares

if __name__ == '__main__':
    filename = 'input03.txt'
    tree_map = getInput(filename)
    tree_locations = getTreeLocations(tree_map)
    num_squares = countAllSquares(tree_locations)
    print(f'Part 1: {num_squares}')
