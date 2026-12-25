class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        ROWS, COLS = len(grid), len(grid[0])
        DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)] 
        queue = deque()
        visit = set()


        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 0:
                    queue.append((row, col))
        
        dist = 0
        while queue:
            for _ in range(len(queue)):
                row, col = queue.popleft()
                grid[row][col] = dist

                for dr, dc in DIRECTIONS:
                    nr, nc = row + dr, col + dc
                    if (0 <= nr < ROWS and 0 <= nc < COLS) and grid[nr][nc] == INF and (nr, nc) not in visit:
                        queue.append((nr, nc))
                        visit.add((nr, nc))
            dist += 1 







