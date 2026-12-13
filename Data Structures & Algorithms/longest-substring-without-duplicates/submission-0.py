class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mapper=defaultdict(int)
        curr=""
        final=0
        start=0
        for end in range(len(s)):
            mapper[s[end]]+=1
            while mapper[s[end]]>1:
                mapper[s[start]]-=1
                if mapper[s[start]]==0:
                    del mapper[s[start]]
                start+=1
            final=max(final,end-start+1)
        return final