class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        sert = set()
        for num in nums:
            if num in sert:
                return True
            sert.add(num)
        return False
