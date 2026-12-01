class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # dfs
        # island - land adjacent by horizontal and vertical
        # land is #1 and water is #0
        # returning a max count 

        ROWS = len(grid)
        COLS = len(grid[0])

        directions = [
            (0,1),
            (0,-1),
            (1,0),
            (-1,0)
        ]

        visited = set()
        best = 0

        def dfs(r,c):
            visited.add((r,c))
            total = 1
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if (0<=nr<ROWS and 0<=nc<COLS and grid[nr][nc] == 1 and (nr,nc) not in visited):
                    total += dfs(nr, nc)
            return total            
        
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) not in visited and grid[r][c] == 1:
                    current = dfs(r,c)
                    best = max(best, current)
        return best


