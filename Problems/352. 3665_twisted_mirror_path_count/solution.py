class Solution:
    def uniquePaths(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        MOD = 10**9 + 7
        
        if m == 1 and n == 1:
            return 1
            
        dp = [[[0, 0] for _ in range(n)] for _ in range(m)]
        
        if n > 1:
            dp[0][1][0] = 1
        if m > 1:
            dp[1][0][1] = 1
            
        for r in range(m):
            for c in range(n):
                if r == 0 and c == 0:
                    continue
                if r == m - 1 and c == n - 1:
                    continue
                    
                w0 = dp[r][c][0]
                w1 = dp[r][c][1]
                
                if not w0 and not w1:
                    continue
                     
                if grid[r][c] == 0:
                    tot = (w0 + w1) % MOD
                    if c + 1 < n:
                        dp[r][c + 1][0] = (dp[r][c + 1][0] + tot) % MOD
                    if r + 1 < m:
                        dp[r + 1][c][1] = (dp[r + 1][c][1] + tot) % MOD
                else:
                    if c + 1 < n:
                        dp[r][c + 1][0] = (dp[r][c + 1][0] + w1) % MOD
                    if r + 1 < m:
                        dp[r + 1][c][1] = (dp[r + 1][c][1] + w0) % MOD
                        
        return (dp[m - 1][n - 1][0] + dp[m - 1][n - 1][1]) % MOD
