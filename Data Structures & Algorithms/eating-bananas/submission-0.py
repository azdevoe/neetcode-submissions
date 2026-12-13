class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        res=max(piles)
        maxVal=max(piles)
        left=1
        curr=0
        def helper(mid):
            tot=0
            for num in piles:
                if mid>num:
                    tot+=1
                else:
                    tot+=math.ceil(num/mid)
            return tot
        right=maxVal
        while left<right:
            mid=left+(right-left)//2
            if helper(mid)<=h:
                res=min(res,mid)
                right=mid
            else:
                left=mid+1
        return res
