class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        DIRECTIONS = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        ROWS, COLS = len(grid), len(grid[0])


        def dfs(row, col):
            if not (0 <= row < ROWS and 0 <= col < COLS) or grid[row][col] == "0":
                return
            
            grid[row][col] = "0"

            for dr, dc in DIRECTIONS:
                nr, nc = row + dr, col + dc
                dfs(nr, nc)
        
        res = 0
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == "1":
                    dfs(row, col)
                    res += 1
        
        return res
