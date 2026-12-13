class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mapp=defaultdict(list)
        final=[]
        for char in strs:
            count=[0]*26
            for s in char:
                count[ord(s)-ord("a")]+=1
            mapp[tuple(count)].append(char)
        
        for values in mapp.values():
            final.append(values)
        return final