class Solution:
    def add_fixed_width(self, a, b, width=32):
        mask = (1 << width) - 1
        a &= mask
        b &= mask

        while b != 0:
            carry = (a & b) << 1
            a = (a ^ b) & mask
            b = carry & mask

        #Convert the fixed-width bit pattern to a signed integer
        sign_bit = 1 << (width - 1)
        if a & sign_bit:
            return a - (1 << width)
        return a
    def getSum(self, a: int, b: int) -> int:
        return self.add_fixed_width(a,b)