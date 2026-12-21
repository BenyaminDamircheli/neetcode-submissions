class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        DIRECTIONS = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        ROWS, COLS = len(grid), len(grid[0])
        area = 0
        visited = set()

        def dfs(row, col) -> int:
            if not (0 <= row < ROWS and 0 <= col < COLS) or (row, col) in visited or grid[row][col] == 0:
                return 0
            
            visited.add((row, col))

            return 1 + dfs(row + 1, col) + dfs(row - 1, col) + dfs(row, col + 1) + dfs(row, col - 1)
        
        for row in range(ROWS):
            for col in range(COLS):
                curr = dfs(row, col)
                area = max(area, curr)
        
        return area
        
        