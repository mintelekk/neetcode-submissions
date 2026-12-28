from functools import lru_cache
class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        @lru_cache(None)
        def dfs(i, j):
            #Base case boths strings must be fully matched.
            if j == len(p):
                return i == len(s)
        
            #Handle '.'
            if p[j] == '.':
                if j < len(p) - 1 and p[j + 1] == '*':
                    #Use zero dots, or consume one character with '.*'.
                    return dfs(i, j+2) or (
                        i < len(s) and dfs(i + 1, j)
                    )
                return i < len(s) and dfs(i + 1, j + 1)
            
            #Handle a literal character
            if j < len(p) - 1 and p[j + 1] == '*':
                #Use zero copies, or consume one matching character.
                return dfs(i, j + 2) or (
                    i < len(s) and s[i] == p[j] and dfs(i + 1, j)
                )

            #No * this character must match exactly.
            return i < len(s) and s[i] == p[j] and dfs(i + 1, j + 1)

        return dfs(0,0)