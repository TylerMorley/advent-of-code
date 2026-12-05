# usr/bin/env python

def getInput(filename):
    with open(filename) as f:
        return [x.strip() for x in list(f)[0].split(' ')]

def buttonAppend(value, display):
    if display == 0:
        return value
    else:
        return int(str(display) + str(value))

def buttonMultiply(value, display):
    return display * value

def buttonDivide(value, display):
    return display // value

def buttonReplace(values, display):
    a,b = values
    return int(str(display).replace(str(a), str(b)))

def buttonOctal(display):
    return (int(oct(display)[2:]))

def buttonBackspace(display):
    if len(str(display)) == 1:
        return 0
    else:
        return int(str(display)[:-1])

def tryButton(button, display):
    insides = button[1:-1]

    if insides.isdigit():
        return buttonAppend(int(insides), display)
    elif insides[0] == '*':
        return buttonMultiply(int(insides[1:]), display)
    elif insides[0] == '/':
        return buttonDivide(int(insides[1:]), display)
    elif '->' in insides:
        values = [int(x) for x in insides.split('->')]
        return buttonReplace(values, display)
    elif insides == 'oct':
        return buttonOctal(display)
    elif insides == 'bksp':
        return buttonBackspace(display)

def tryButtons(buttons, displays):
    output = []
    for display in displays:
        new_displays = [tryButton(b, display) for b in buttons]
        output += new_displays
    return output

def getReachableNumbers(buttons):
    displays_reached = [0]
    current_displays = [0]
    for i in range(3):
        new_displays = list(set(tryButtons(buttons, current_displays)))
        novel_displays = [x for x in new_displays if x not in displays_reached]

        current_displays = novel_displays
        displays_reached += novel_displays

    return sum(displays_reached)

def getAllReachableNumbers(buttons):
    displays_reached = [0]
    current_displays = [0]
    while len(current_displays) > 0:
        new_displays = list(set(tryButtons(buttons, current_displays)))
        novel_displays = [x for x in new_displays if x not in displays_reached]
        novel_displays = [x for x in novel_displays if len(str(x)) <= 4]

        current_displays = novel_displays
        displays_reached += novel_displays

    return sum(displays_reached)

if __name__ == '__main__':
    buttons = getInput('input05.txt')
    reachable = getReachableNumbers(buttons)
    print(f'Part 1: {reachable}') 

    all_reachable = getAllReachableNumbers(buttons)
    print(f'Part 2: {all_reachable}')
