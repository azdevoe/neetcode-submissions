class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        arr=sorted(nums)
        length=1
        final=1
        for i in range(1,len(arr)):
            if arr[i] - arr[i-1]==1:
                length+=1
                final=max(final,length)
            elif arr[i]==arr[i-1]:continue
            else:
                length=1
        return final

2,3,4,4,5,10,20
2