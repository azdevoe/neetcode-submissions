class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        marp = defaultdict(list)
        for strr in strs:
            key = sorted(strr)
            marp[tuple(key)].append(strr)
        return list(marp.values())
