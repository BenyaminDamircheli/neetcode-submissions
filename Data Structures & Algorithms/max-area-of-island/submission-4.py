class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        area = 0

        def dfs(row, col) -> int:
            if not (0 <= row < ROWS and 0 <= col < COLS) or grid[row][col] == 0:
                return 0
            
            grid[row][col] = 0

            return 1 + dfs(row + 1, col) + dfs(row - 1, col) + dfs(row, col + 1) + dfs(row, col - 1)
        
        for row in range(ROWS):
            for col in range(COLS):
                curr = dfs(row, col)
                area = max(area, curr)
        
        return area
        
        