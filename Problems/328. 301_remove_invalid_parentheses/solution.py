class Solution:
    def removeInvalidParentheses(self, s: str) -> list[str]:
        def remove(string, last_i, last_j, par):
            count = 0
            for i in range(last_i, len(string)):
                if string[i] == par[0]: 
                    count += 1
                if string[i] == par[1]: 
                    count -= 1
                if count >= 0: 
                    continue
                
                for j in range(last_j, i + 1):
                    if string[j] == par[1] and (j == last_j or string[j - 1] != par[1]):
                        remove(string[:j] + string[j + 1:], i, j, par)
                return
            
            reversed_s = string[::-1]
            if par[0] == '(':
                remove(reversed_s, 0, 0, (')', '('))
            else:
                ans.append(reversed_s)
                
        ans = []
        remove(s, 0, 0, ('(', ')'))
        return ans 
