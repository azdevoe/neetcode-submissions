class Solution:

    def encode(self, strs: List[str]) -> str:
        result=[]
        for charr in strs:
            result.append(f"{len(charr)}#{charr}")
        return "".join(result)
        #      5#hello5#world
    def decode(self, s: str) -> List[str]:
        i=0
        final=[]
        while i<len(s):
            j=i
            while s[j]!="#":
                j+=1
            length=int(s[i:j])
            final.append(s[j+1:j+1+length])
            i=j+1+length
        return final
