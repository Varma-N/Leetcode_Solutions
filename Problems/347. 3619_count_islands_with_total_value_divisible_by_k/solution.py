class Solution:
    def countIslands(self, grid: List[List[int]], k: int) -> int:
        m = len(grid)
        n = len(grid[0])
        valid_islands_count = 0
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] > 0:
                    island_sum = grid[i][j]
                    grid[i][j] = 0
                    stack = [(i, j)]
                    
                    while stack:
                        r, c = stack.pop()
                        
                        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                            nr, nc = r + dr, c + dc
                            
                            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] > 0:
                                island_sum += grid[nr][nc]
                                stack.append((nr, nc))
                                grid[nr][nc] = 0
                                
                    if island_sum % k == 0:
                        valid_islands_count += 1
                        
        return valid_islands_count