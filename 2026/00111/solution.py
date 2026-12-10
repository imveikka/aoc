from sys import argv


def silver(puzzle):
    lines = puzzle.splitlines()
    seed = lines[0][6:]
    start = int(lines[1][16:])
    length = int(lines[2][17:])
    
    N = 0
    while len(seed) < start + length -1:
        seed += seed[N:N+N+1][::-1]
        N += 1

    print(seed[start-1:start+length-1])


def gold(puzzle):

    lines = puzzle.splitlines()
    seed = lines[0][6:]
    start = int(lines[1][16:]) + 100000000000000
    length = int(lines[2][17:])
    n = len(seed)
    N = int(((1 - 8 * (len(seed) - start - length))**0.5) / 2)

    i = 0
    while len(seed) < 2*N:
        seed += seed[i:i+i+1][::-1]
        i += 1
    tail = seed[N-2:N+N-3][::-1] + seed[N-1:N+N-1][::-1] + seed[N:N+N+1][::-1]

    start = start - (n + (N*N + 3*N + 2) // 2) - 1
    print(tail[start:][:length])


with open(argv[1]) as f:
    puzzle = f.read()

silver(puzzle)
gold(puzzle)
