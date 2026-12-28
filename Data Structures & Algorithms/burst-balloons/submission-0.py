from typing import List

class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        # Add boundary balloons that are never burst.
        nums = [1] + nums + [1]
        n = len(nums)

        # dp[left][right] = max coins from bursting balloons
        # strictly between left and right.
        dp = [[0] * n for _ in range(n)]

        # Consider intervals from shortest to longest.
        for length in range(2, n):
            for left in range(n - length):
                right = left + length

                # Choose the last balloon burst in this interval.
                for last in range(left + 1, right):
                    coins = (
                        dp[left][last]
                        + nums[left] * nums[last] * nums[right]
                        + dp[last][right]
                    )
                    dp[left][right] = max(dp[left][right], coins)

        return dp[0][n - 1]
