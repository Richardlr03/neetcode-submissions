from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        count = 0
        n = len(grid)
        m = len(grid[0])
        q = deque([])
        dir = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    count += 1
                elif grid[i][j] == 2:
                    q.append((i, j, 0))

        if count == 0:
            return 0
        while q:
            x, y, d = q.popleft()
            for dx, dy in dir:
                nx = x + dx
                ny = y + dy
                if 0 <= nx < n and 0 <= ny < m and grid[nx][ny] == 1:
                    count -= 1
                    grid[nx][ny] = 2
                    q.append((nx, ny, d+1))

            if count == 0:
                return d+1

        return -1

        