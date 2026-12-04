class Solution:
    def reverse(self, x: int) -> int:
        max1 =  2147483647
        min1 = -2147483648
        ans = 0
        modulo= 10
        negative = False
        if x < 0:
            negative = True
            modulo = -10
        while x != 0:
            
            digit = int( x % modulo)
            x = int(x / 10)
            ans *= 10
            ans += digit
            ans = int(ans)
            print(ans, digit)
            
        if negative:
            ans = int(ans)
        if ans > max1 or ans < min1:
            ans = 0
        return ans