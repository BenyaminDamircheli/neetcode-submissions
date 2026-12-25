from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        visit = set()
        ROWS, COLS = len(grid), len(grid[0])
        DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))
        queue = deque()
        fresh = 0

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 2:
                    queue.append((row, col))
                elif grid[row][col] == 1:
                    fresh += 1
        
        time = 0
        while queue and fresh > 0:
            time += 1
            for _ in range(len(queue)):
                row, col = queue.popleft()

                for dr, dc in DIRECTIONS:
                    nr, nc = row + dr, col + dc
                    if (0 <= nr < ROWS and 0 <= nc < COLS) and (nr, nc) not in visit and grid[nr][nc] == 1:
                        queue.append((nr, nc))
                        visit.add((nr, nc))
                        fresh -= 1
            
        return time if fresh == 0 else -1

                
                
        
        



            









        