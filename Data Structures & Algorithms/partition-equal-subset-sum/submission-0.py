from functools import cache
class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False
        target_sum = sum(nums) // 2
        @cache
        def dfs(i, current_target):
            if current_target == 0:
                return True
            if current_target < 0 or i == len(nums):
                return False
            result = dfs(i+1, current_target)
            if current_target >= nums[i]:
                result = result or dfs(i+1, current_target - nums[i])
            return result
        return dfs(0, target_sum)
