class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        ans = []
        i = -1
        if digits[i] == 9:
            d = digits[i]
            while d == 9 and -i < len(digits):
                print("inside while")
                i -= 1
                ans.insert(0, 0)
                d = digits[i]
            if d == 9 and -i == len(digits):
                ans.insert(0, 0)
                ans.insert(0, 1)
            else:
                ans.insert(0, digits[i] + 1)
            return digits[0:len(digits) + i] + ans
        else:
            digits[-1] += 1
            return digits