class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        total_sum = 0
        for i in range(len(nums)):
            seen = set()
            for j in range(i, len(nums)):
                seen.add(nums[j])
                total_sum += len(seen) ** 2
        return total_sum