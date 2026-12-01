class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        ans = nums[0]
        curMax = nums[0]
        curMin = nums[0]
        for i in nums[1:]:
            newMax = max(i, i * curMax, i * curMin)
            newMin = min(i, i * curMax, i * curMin)
            curMax = newMax
            curMin = newMin
            if curMax > ans:
                ans = curMax
        return ans