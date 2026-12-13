class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen=False
        setter=set()
        i=0
        while seen == False and i<len(nums):
            if nums[i] in setter :
                seen=True
            setter.add(nums[i])
            i+=1
        if seen==True:
            return True
        return False
        