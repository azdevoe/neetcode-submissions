class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix=[1]*len(nums)
        suffix=[1]*len(nums)
        final=[1]*len(nums)
        for i in range(1,(len(nums))):
            suffix[i] = nums[i-1]*suffix[i-1]
        for i in range(len(nums)-2,-1,-1):
            prefix[i]=nums[i+1]*prefix[i+1]
        for i in range(len(nums)):
            final[i]=prefix[i]*suffix[i]
        return final