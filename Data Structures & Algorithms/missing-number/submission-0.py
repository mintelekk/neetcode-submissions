class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        xor_range = 0
        for i in range(1, n+1):
            xor_range = xor_range ^ i
        xor_array = nums[0]
        for n in nums[1:]:
            xor_array = xor_array ^ n
        return xor_range ^ xor_array