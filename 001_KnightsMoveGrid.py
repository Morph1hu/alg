from collections import deque


def knight_moves(n):
    moves = [(2, 1), (2, -1), (-2, 1), (-2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2)]
    lepes = [[-1 for _ in range(n)] for _ in range(n)]
    lepes[0][0] = 0

    q = deque([(0, 0)])
    #print(q)

    while q:
        x, y = q.popleft()
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < n and lepes[nx][ny] == -1:
                lepes[nx][ny] = lepes[x][y] + 1
                q.append((nx, ny))

    for row in lepes:
        for elem in row:
            print(elem, end=' ')
        print()


# Input
n = int(input())
knight_moves(n)