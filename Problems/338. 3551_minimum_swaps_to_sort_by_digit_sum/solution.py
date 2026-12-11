class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        def digit_sum(n):
            return sum(int(d) for d in str(n))
            
        arr = [(digit_sum(num), num, i) for i, num in enumerate(nums)]
        arr.sort()
        
        visited = [False] * len(nums)
        swaps = 0
         
        for i in range(len(nums)):
            if visited[i] or arr[i][2] == i:
                continue
            
            cycle_size = 0
            j = i
            while not visited[j]:
                visited[j] = True
                j = arr[j][2]
                cycle_size += 1
            
            if cycle_size > 0:
                swaps += (cycle_size - 1)
                
        return swaps
