from functools import cache

class Solution:
    @cache
    def climbStairs(self, n: int) -> int:

        # base case: 1,2 steps
        if n <= 2:
            return n
        
        return self.climbStairs(n-1) + self.climbStairs(n-2)
