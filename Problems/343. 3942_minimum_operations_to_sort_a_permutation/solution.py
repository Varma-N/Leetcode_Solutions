class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        forward_breaks = 0
        backward_breaks = 0
        
        for i in range(n):
            if nums[i] > nums[(i + 1) % n]:
                forward_breaks += 1
            if nums[i] < nums[(i + 1) % n]:
                backward_breaks += 1
                
        idx = nums.index(0)
        ans = float('inf')
        
        if forward_breaks <= 1:
            ans = min(ans, idx, n - idx + 2)
            
        if backward_breaks <= 1:
            ans = min(ans, n - idx, idx + 2)
             
        return ans if ans != float('inf') else -1
