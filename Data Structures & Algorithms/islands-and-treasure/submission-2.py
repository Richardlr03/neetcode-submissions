from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        n = len(grid)
        m = len(grid[0])
        q = deque()
        dir = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 0:
                    q.append((i, j))

        while q:
            x, y = q.popleft()
            for dx, dy in dir:
                vx = x + dx
                vy = y + dy
                if 0 <= vx < n and 0 <= vy < m and grid[vx][vy] == 2147483647:
                    grid[vx][vy] = grid[x][y] + 1
                    q.append((vx, vy))                 


        