class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        logs.sort(key=lambda item: item[1])
        sorted_queries = sorted([(q, i) for i, q in enumerate(queries)])
        
        ans = [0] * len(queries)
        freq = [0] * (n + 1)
        unique_servers = 0
        
        left = 0
        right = 0
        m = len(logs)
        
        for q, idx in sorted_queries:
            while right < m and logs[right][1] <= q:
                server = logs[right][0]
                if freq[server] == 0:
                    unique_servers += 1
                freq[server] += 1
                right += 1
            
            while left < m and logs[left][1] < q - x:
                server = logs[left][0]
                freq[server] -= 1
                if freq[server] == 0:
                    unique_servers -= 1
                left += 1
            
            ans[idx] = n - unique_servers
            
        return ans