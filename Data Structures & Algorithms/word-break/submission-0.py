from functools import lru_cache
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        @lru_cache(None)
        def dfs(i):
            if i == len(s):
                return True
            ans = False
            for w in wordDict:
                if s.startswith(w, i):
                    ans = ans or dfs(i + len(w))
            return ans
        return dfs(0)