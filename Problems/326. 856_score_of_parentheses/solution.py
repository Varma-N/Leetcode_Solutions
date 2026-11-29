class Solution:
    def scoreOfParentheses(self, s: str) -> int:
        stack = []
        current_score = 0

        for i in s: 
            if i == '(':
                stack.append(current_score)
                current_score = 0
            else:
                if current_score == 0:
                    inner_score = 1 
                else:
                    inner_score = 2 * current_score
                outer_score = stack.pop()
                current_score = inner_score + outer_score
        return current_score 
