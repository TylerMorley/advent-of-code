#! usr/bin/env python
import math

def getInputs(filename):
    with open(filename) as f:
        ids = [int(x) for x in f]
        return ids

def countIds(ids):
    unique_ids = set(ids)
    counts = []
    for u_id in unique_ids:
        num_containers = ids.count(u_id)
        counts.append([u_id, num_containers])

    return counts

def getTopThree(counted_ids):
    sorted_ids = sorted(counted_ids, key=lambda x: x[1], reverse=True)
    top_three = [x[0] for x in sorted_ids[:3]]

    return math.prod(top_three)

def getBottomThree(counted_ids):
    sorted_ids = sorted(counted_ids, key=lambda x: x[1])
    bottom_three = [x[0] for x in sorted_ids[:3]]

    return math.prod(bottom_three)

if __name__ == '__main__':
    filename = 'input01.txt'
    ids = getInputs(filename)
    counted_ids = countIds(ids)
    top_three = getTopThree(counted_ids)
    print(f'Part 1: {top_three}')

    bottom_three = getBottomThree(counted_ids)
    print(f'Part 2: {bottom_three}')
