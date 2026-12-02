from functools import lru_cache
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        @lru_cache(None)
        def dfs(i_0, i):
            if i == len(nums):
                return 0
            if i_0 == -1 or nums[i] > nums[i_0]:
                return max(dfs(i_0, i+1), 1+ dfs(i,i+1))
            else:
                return dfs(i_0, i+1)
        return dfs(-1, 0)