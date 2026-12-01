class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])

        def dfs(r,c):
            if (r < 0 or r >= ROWS or c < 0 or c >= COLS or grid[r][c] != 1):
                return 0

            grid[r][c] = 0

            down = dfs(r+1,c)
            up = dfs(r-1,c)
            right = dfs(r,c+1)
            left = dfs(r,c-1)
            return 1 + down + up + right + left

        max_area = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    size = dfs(r,c)
                    max_area = max(size, max_area)
        return max_area