#Move Zeroes

def move_zeroes(input):
    pos = 0
    for i in input:
        if i != 0:
            input[pos] = i
            pos += 1
    for i in range(pos, len(input)):
        input[pos] = 0
        pos += 1
    return input
print(move_zeroes([0,1,0,3,12]))