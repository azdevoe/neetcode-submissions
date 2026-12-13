class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        if len(nums)==1: return 1
        myset=set(nums[i] for i in range(len(nums)))
        final=0
        for num in myset:
            longest=1
            if num-1 in myset:
                continue
            else:
                while num +1 in myset:
                    longest+=1
                    num=num+1
                final=max(final,longest)
        return final
        