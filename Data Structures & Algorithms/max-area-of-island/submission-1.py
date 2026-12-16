class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ans = 0
        visited = set()

        n = len(grid)
        m = len(grid[0])

        dir = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1 and (i, j) not in visited:
                    visited.add((i, j))
                    stack = [(i, j)]
                    cur = 0
                    while stack:
                        x, y = stack.pop(0)
                        cur += 1
                        for dx, dy in dir:
                            vx = x+dx
                            vy = y+dy
                            if 0 <= vx < n and 0 <= vy < m and (vx, vy) not in visited and grid[vx][vy] == 1:
                                visited.add((vx, vy))
                                stack.append((vx, vy))
                    ans = max(ans, cur)

        return ans
