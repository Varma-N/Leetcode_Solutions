import sys
class Solution:
    def palindromePath(self, n: int, edges: list[list[int]], s: str, queries: list[str]) -> list[bool]:
        sys.setrecursionlimit(200000)
        
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
            
        LOG = 17
        up = [[0] * LOG for _ in range(n)]
        depth = [0] * n
        tin = [0] * n
        tout = [0] * n
        timer = 0
        
        def dfs(u, p, d):
            nonlocal timer
            tin[u] = timer
            timer += 1
            up[u][0] = p
            depth[u] = d
            for i in range(1, LOG):
                up[u][i] = up[up[u][i-1]][i-1]
            for v in adj[u]:
                if v != p:
                    dfs(v, u, d + 1)
            tout[u] = timer - 1
            
        dfs(0, 0, 0)
        
        def get_lca(u, v):
            if depth[u] < depth[v]:
                u, v = v, u
            diff = depth[u] - depth[v]
            for i in range(LOG):
                if (diff >> i) & 1:
                    u = up[u][i]
            if u == v:
                return u
            for i in range(LOG - 1, -1, -1):
                if up[u][i] != up[v][i]:
                    u = up[u][i]
                    v = up[v][i]
            return up[u][0]
            
        bit = [0] * (n + 2)
        
        def add(idx, val):
            idx += 1
            while idx <= n:
                bit[idx] ^= val
                idx += idx & (-idx)
                
        def query(idx):
            idx += 1
            res = 0
            while idx > 0:
                res ^= bit[idx]
                idx -= idx & (-idx)
            return res
            
        vals = [1 << (ord(c) - 97) for c in s]
        
        for i in range(n):
            add(tin[i], vals[i])
            add(tout[i] + 1, vals[i])
            
        ans = []
        for q in queries:
            parts = q.split()
            if parts[0] == "update":
                u = int(parts[1])
                c = parts[2]
                new_val = 1 << (ord(c) - 97)
                diff = vals[u] ^ new_val
                vals[u] = new_val
                add(tin[u], diff)
                add(tout[u] + 1, diff)
            else:
                u = int(parts[1])
                v = int(parts[2])
                lca = get_lca(u, v)
                mask_u = query(tin[u])
                mask_v = query(tin[v])
                mask_lca = vals[lca]
                
                path_mask = mask_u ^ mask_v ^ mask_lca
                ans.append(path_mask & (path_mask - 1) == 0)
                 
        return ans
