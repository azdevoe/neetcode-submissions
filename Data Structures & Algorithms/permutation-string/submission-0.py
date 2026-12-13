class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        start=0
        s1_counter=Counter(s1)
        s2_map=defaultdict(int)
        for end in range(len(s2)):
            s2_map[s2[end]]+=1
            if end>=len(s1)-1:
                if s2_map==s1_counter:
                    return True
                s2_map[s2[start]]-=1
                if s2_map[s2[start]]==0:
                    del s2_map[s2[start]]
                start+=1
        return False
            
