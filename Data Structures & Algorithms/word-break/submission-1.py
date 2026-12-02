from functools import lru_cache
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        #Memoization cache to improve on exponential time
        @lru_cache(None)
        def dfs(i):
        #At end of string means answer is found
            if i == len(s):
                return True
            ans = False
            #Decision tree branch at each prefix word of s
            for w in wordDict:
                #Check if prefix and boolean logic for answer
                if s.startswith(w, i):
                    ans = ans or dfs(i + len(w))
            return ans
        #Start case i = 0
        return dfs(0)