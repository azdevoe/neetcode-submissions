class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        marp = {}
        for i in range(len(nums)):
            finalAns = target -nums[i]
            if finalAns in marp:
                return [marp.get(finalAns),i]
            marp[nums[i]]=i
