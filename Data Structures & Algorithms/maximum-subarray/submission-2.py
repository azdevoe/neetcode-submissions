class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        final=nums[0]
        curr=0
        
        for num in nums:
            curr=max(curr,0)
            curr+=num
            final = max(curr,final)
        return final