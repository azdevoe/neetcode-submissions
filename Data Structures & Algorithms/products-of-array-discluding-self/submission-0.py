class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        self.prefix=[0]*len(nums)
        self.suffix=[0]*len(nums)
        self.final=[0]*len(nums)

        self.prefix[0]=1
        self.suffix[-1]=1

        for i in range(1,len(nums)):
            self.prefix[i]=self.prefix[i-1]*nums[i-1]
        for i in range(len(nums)-2,-1,-1):
            self.suffix[i]=self.suffix[i+1]*nums[i+1]
        for i in range(len(nums)):
            self.final[i]=self.prefix[i]*self.suffix[i]
        return self.final