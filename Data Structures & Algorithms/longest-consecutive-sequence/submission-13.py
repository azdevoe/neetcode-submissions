class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sett=set()
        curr=1
        longest=0
        for num in nums:
            sett.add(num)
        for num in sett:
            if num-1 in sett:
                continue
            while num+1 in sett:
                curr+=1
                num=num+1
            longest=max(longest,curr)
            curr=1
        return longest