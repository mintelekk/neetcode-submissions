class Solution:
    def isHappy(self, n: int) -> bool:
        visited_nums = set()
        def sum_of_digits(n):
            ans = 0
            for d in str(n):
                ans += int(d)**2
            return ans
        
        while n not in visited_nums:
            visited_nums.add(n)
            n = sum_of_digits(n)
            print(n)
        if n == 1:
            return True
        else:
            return False