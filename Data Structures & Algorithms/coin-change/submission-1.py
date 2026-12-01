from functools import lru_cache
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        @lru_cache(None)
        def dfs(remaining):
            if remaining == 0:
                return 0
            if remaining < 0:
                return float("inf")
            best = float("inf")

            for coin in coins:
                best = min(best, 1 + dfs(remaining - coin))
            return best
        result = dfs(amount)
        return -1 if result == float("inf") else result