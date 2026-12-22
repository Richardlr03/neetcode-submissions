from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        n = len(board)
        m = len(board[0])
        visited = set()
        dir = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for i in range(n):
            for j in range(m):
                if (i, j) not in visited and board[i][j] == "O":
                    visited.add((i, j))
                    q = deque([(i, j)])
                    coor = [(i, j)]
                    flag = True
                    while q:
                        x, y = q.popleft()
                        if x == 0 or x == n-1 or y == 0 or y == m-1:
                            flag = False
                        for dx, dy in dir:
                            nx = x + dx
                            ny = y + dy
                            if nx >=0 and nx < n and ny >= 0 and ny < m and (nx, ny) not in visited and board[nx][ny] == "O":
                                visited.add((nx, ny))
                                coor.append((nx, ny))
                                q.append((nx, ny))
                    if flag:
                        for x, y in coor:
                            board[x][y] = "X"