class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        to_remove = []
        ans = 0
        for i, n in enumerate(nums):
            if n == val:
                to_remove.append(i)
            else:
                ans += 1
        for i in to_remove[::-1]:
            nums.pop(i)
        return ans
        