class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix=[1]*len(nums)
        suffix = [1]*len(nums)
        ret=[1]*len(nums)
        final=1
        for num in nums:
            final*=num
        suf=final
        for i in range(1,len(prefix)):
            prefix[i]=prefix[i-1]*nums[i-1]
        for i in range(len(prefix)-2,-1,-1):
            suffix[i]=suffix[i+1]*nums[i+1]
        for m in range(len(nums)):
            ret[m]=prefix[m]*suffix[m]
        return ret
