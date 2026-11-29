class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        hashTable = {}
        def climb(n):
            if n >= len(cost):
                return 0
            if n in hashTable:
                return hashTable[n]
            else:
                hashTable[n] = cost[n] + min(climb(n+1), climb(n+2))
                return hashTable[n]

        return min(climb(0), climb(1))