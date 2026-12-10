class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        sum1 = [0] * (4 * n)
        sum2 = [0] * (4 * n)
        lazy = [0] * (4 * n)

        def apply(node: int, l: int, r: int, val: int) -> None:
            length = r - l + 1
            sum2[node] = (sum2[node] + 2 * val * sum1[node] + val * val * length) % MOD
            sum1[node] = (sum1[node] + val * length) % MOD
            lazy[node] = (lazy[node] + val) % MOD

        def push(node: int, l: int, r: int) -> None:
            if lazy[node] != 0:
                mid = (l + r) // 2
                apply(node * 2, l, mid, lazy[node])
                apply(node * 2 + 1, mid + 1, r, lazy[node])
                lazy[node] = 0

        def update(node: int, l: int, r: int, ql: int, qr: int, val: int) -> None:
            if ql <= l and r <= qr:
                apply(node, l, r, val)
                return
            push(node, l, r)
            mid = (l + r) // 2
            if ql <= mid:
                update(node * 2, l, mid, ql, qr, val)
            if qr > mid:
                update(node * 2 + 1, mid + 1, r, ql, qr, val)
            sum1[node] = (sum1[node * 2] + sum1[node * 2 + 1]) % MOD
            sum2[node] = (sum2[node * 2] + sum2[node * 2 + 1]) % MOD

        last = {}
        ans = 0
        for i, x in enumerate(nums):
            start = last.get(x, -1) + 1
            update(1, 0, n - 1, start, i, 1)
            ans = (ans + sum2[1]) % MOD
            last[x] = i

        return ans