class Solution:
    def sortableIntegers(self, nums: list[int]) -> int:
        n = len(nums)
        sorted_nums = sorted(nums)
        ans = 0
        
        for k in range(1, n + 1):
            if n % k != 0:
                continue
            
            valid = True
            for i in range(0, n, k):
                A = nums[i:i+k]
                B = sorted_nums[i:i+k]
                
                drop_idx = -1
                for j in range(k - 1):
                    if A[j] > A[j+1]:
                        if drop_idx != -1:
                            valid = False
                            break
                        drop_idx = j + 1
                
                if not valid:
                    break
                    
                if drop_idx != -1 and A[-1] > A[0]:
                    valid = False
                    break
                    
                if drop_idx == -1:
                    if A != B:
                        valid = False
                        break
                else:
                    if A[drop_idx:] + A[:drop_idx] != B:
                        valid = False
                        break
            
            if valid:
                ans += k
                
        return ans