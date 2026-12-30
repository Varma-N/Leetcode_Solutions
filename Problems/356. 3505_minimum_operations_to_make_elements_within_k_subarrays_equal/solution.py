import heapq
from typing import List

class MedianWindow:
    def __init__(self, size, n):
        self.k = size
        self.left = []
        self.right = []
        self.left_sum = 0
        self.right_sum = 0
        self.left_cnt = 0
        self.right_cnt = 0
        self.in_left = [False] * n
        self.deleted = [False] * n

    def add(self, val, idx):
        if not self.left or val <= -self.left[0][0]:
            heapq.heappush(self.left, (-val, idx))
            self.left_sum += val
            self.left_cnt += 1
            self.in_left[idx] = True
        else:
            heapq.heappush(self.right, (val, idx))
            self.right_sum += val
            self.right_cnt += 1
            self.in_left[idx] = False
        self.balance()

    def remove(self, val, idx):
        self.deleted[idx] = True
        if self.in_left[idx]:
            self.left_sum -= val
            self.left_cnt -= 1
        else:
            self.right_sum -= val
            self.right_cnt -= 1
        self.balance()

    def balance(self):
        target_left = (self.left_cnt + self.right_cnt + 1) // 2
        
        while self.left_cnt > target_left:
            self._clean_left()
            if not self.left: break
            val, idx = heapq.heappop(self.left)
            val = -val
            self.left_sum -= val
            self.left_cnt -= 1
            heapq.heappush(self.right, (val, idx))
            self.right_sum += val
            self.right_cnt += 1
            self.in_left[idx] = False

        while self.left_cnt < target_left:
            self._clean_right()
            if not self.right: break
            val, idx = heapq.heappop(self.right)
            self.right_sum -= val
            self.right_cnt -= 1
            heapq.heappush(self.left, (-val, idx))
            self.left_sum += val
            self.left_cnt += 1
            self.in_left[idx] = True

        self._clean_left()
        self._clean_right()

    def _clean_left(self):
        while self.left and self.deleted[self.left[0][1]]:
            heapq.heappop(self.left)

    def _clean_right(self):
        while self.right and self.deleted[self.right[0][1]]:
            heapq.heappop(self.right)

    def get_cost(self):
        self._clean_left()
        median = -self.left[0][0] if self.left else 0
        return (self.left_cnt * median - self.left_sum) + (self.right_sum - self.right_cnt * median)

class Solution:
    def minOperations(self, nums: List[int], x: int, k: int) -> int:
        n = len(nums)
        costs = [0] * (n - x + 1)
        window = MedianWindow(x, n)
        
        for i in range(x):
            window.add(nums[i], i)
        costs[0] = window.get_cost()
        
        for i in range(x, n):
            window.remove(nums[i - x], i - x)
            window.add(nums[i], i)
            costs[i - x + 1] = window.get_cost()

        dp = [0] * (n + 1)
        
        for i in range(1, k + 1):
            new_dp = [float('inf')] * (n + 1)
            for j in range(i * x, n + 1):
                new_dp[j] = min(new_dp[j - 1], dp[j - x] + costs[j - x])
            dp = new_dp 
            
        return int(dp[n])
