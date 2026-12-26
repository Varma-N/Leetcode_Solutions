class Solution:
    def minMoves(self, nums: list[int]) -> int:
        min_val = min(nums)
        moves = 0 
        for i in nums:
            moves += i - min_val
        return moves
