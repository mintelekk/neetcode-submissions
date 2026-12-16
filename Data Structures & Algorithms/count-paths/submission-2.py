from functools import lru_cache
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        @lru_cache(maxsize=None)
        def bfs(r, c):
            if r == m and c == n:
                return 1
            else:
                ans = 0
                if r < m:
                    ans += bfs(r+1,c)
                if c < n:
                    ans += bfs(r, c+1)
                return ans
        return bfs(1,1)