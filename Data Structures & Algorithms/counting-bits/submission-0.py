class Solution:
    def countBits(self, n: int) -> List[int]:
        
        def count_bits(num):
            count = 0
            while num > 0:
                bit = num & 1
                if bit == 1:
                    count += 1
                num = num >> 1
            return count
        return [count_bits(i) for i in range(n+1)]