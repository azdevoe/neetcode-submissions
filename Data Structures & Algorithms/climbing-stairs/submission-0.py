class Solution:
    def climbStairs(self, n: int) -> int:
        return self.sol(n)
    def sol(self,n,memo={}):
        if n in memo:
            return memo[n]
        if n==0: return 1
        if n<0: return 0
        memo[n]=self.sol(n-1,memo)+self.sol(n-2,memo)
        return memo[n]