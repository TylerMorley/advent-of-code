# usr/bin/env python

def getInput(filename):
    with open(filename) as f:
        return list(f)[0].strip()

def getDistance(start, end):
    waypoints = 'roygbv'
    start_pos = waypoints.index(start)
    end_pos = waypoints.index(end)
    wraparound = len(waypoints)

    distance = (end_pos - start_pos) % wraparound
    if distance == 0:
        distance = len(waypoints)

    return distance

def maxDistance(color, program):
    longest = ['', 0]
    for destination in set(program):
        distance = getDistance(color, destination) 
        if distance > longest[1]:
            longest = [destination, distance]

    return longest

def calcDistance(program):
    distance = 0
    cur = 'r'
    for instr in program:
        distance += getDistance(cur, instr)
        cur = instr

    return distance

if __name__ == '__main__':
    filename = 'input02.txt'
    program = getInput(filename)
    distance = calcDistance(program)
    print(f'Part 1: {distance}')
