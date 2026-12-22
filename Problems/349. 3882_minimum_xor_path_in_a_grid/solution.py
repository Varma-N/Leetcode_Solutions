class Solution:
    def minCost(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [set() for _ in range(n)]
        dp[0].add(grid[0][0])
        
        for c in range(1, n):
            dp[c] = {x ^ grid[0][c] for x in dp[c-1]}
            
        for r in range(1, m):
            dp[0] = {x ^ grid[r][0] for x in dp[0]}
            for c in range(1, n):
                dp[c] = {x ^ grid[r][c] for x in dp[c] | dp[c-1]}
                
        return min(dp[-1])