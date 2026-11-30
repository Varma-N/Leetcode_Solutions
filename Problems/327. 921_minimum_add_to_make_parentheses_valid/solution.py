class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        unmatched_open, moves_needed = 0, 0
        for i in s:
            if i == '(':
                unmatched_open += 1
            else:
                if unmatched_open > 0:
                    unmatched_open -= 1
                else:
                    moves_needed += 1
        return unmatched_open + moves_needed 
