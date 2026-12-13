class Solution:
    def minWindow(self, s: str, t: str) -> str:
        start=0
        t_map=Counter(t)
        s_counter=defaultdict(int)
        final=float("inf")
        count=0
        best_start=0
        b=0
        for end in range(len(s)):
            s_counter[s[end]]+=1
            if s_counter[s[end]]==t_map[s[end]]:
                count+=1
            while count==len(t_map):
                new_len = end - start + 1
                if new_len < final:        
                    final = new_len       
                    best_start = start 
                s_counter[s[start]]-=1
                if s_counter[s[start]]<t_map[s[start]]:
                    count-=1
                if s_counter[s[start]]==0:
                    del s_counter[s[start]]
                start+=1
        return "" if final==float("inf") else s[best_start:best_start+final]