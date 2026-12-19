from functools import lru_cache
class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        @lru_cache(maxsize=None)
        def dfs(money, i):
            if money == 0:
                return 1
            if i < 0 or money < 0:
                return 0
            return dfs(money, i-1) + (dfs(money-coins[i], i) if money >= coins[i] else 0)
        return dfs(amount, len(coins)-1)