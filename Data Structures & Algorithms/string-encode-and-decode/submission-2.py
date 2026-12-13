class Solution:

    def encode(self, strs: List[str]) -> str:
        uu=[]
        for string in strs:
            uu.append(f"{len(string)}#{string}")
        return "".join(uu)
    5#hello5#world
    def decode(self, s: str) -> List[str]:
        if not s: return[]
        final=[]
        i=0
        while i<len(s):
            j=i
            while s[j] != "#":
                j+=1
            length=int(s[i:j])
            final.append(s[j+1:j+1+length])
            i=j+1+length
            
            

        return final