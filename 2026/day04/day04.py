# usr/bin/env python

def getInput(filename):
    with open(filename) as f:
        return [x.strip() for x in list(f)]

def createLongBarcode(barcodes):
    long_barcode = ''
    for barcode in barcodes:
        long_barcode += barcode
    return long_barcode

def isAcceptableSequence(sequence, barcode):
    num_repeats = len(barcode) // len(sequence)
    remainder = len(barcode) % len(sequence)

    printed = sequence * num_repeats + sequence[:remainder]

    zipped = zip(barcode, printed)
    compare = [0 if (x[0] == x[1] or x[0] == '?') else 1 for x in zipped]

    return 1 not in compare

def findNextColor(position, jump, barcode):
    i = position
    while barcode[i] == '?':
        i += jump
        if i > len(barcode) - 1:
            return None

    return barcode[i]

def findSequenceAtLength(barcode, length):
    sequence = ''
    for i in range(length):
        if barcode[i] != '?':
            sequence += barcode[i]
        elif barcode[i] == '?':
            next_color = findNextColor(i, length, barcode)
            if next_color:
                sequence += next_color
            else:
                sequence += 'r'
    if isAcceptableSequence(sequence, barcode):
        return sequence
    else:
        return None

def findShortestSequence(barcode):
    for s in range(1, len(barcode) + 1):
        attempt = findSequenceAtLength(barcode, s)
        if attempt is not None:
            return attempt
    
    return None

def getRequiredInstructions(barcodes):
    instructions = 0
    for barcode in barcodes:
        shortest = findShortestSequence(barcode)
        instructions += len(shortest)

    return instructions

if __name__ == '__main__':
    filename = 'input04.txt'
    barcodes = getInput(filename)
    instructions = getRequiredInstructions(barcodes)
    print(f'Part 1: {instructions}')

    long_barcode = [createLongBarcode(barcodes)]
    instructions = getRequiredInstructions(long_barcode)
    print(f'Part 2: {instructions}')
