class Solution:
    def isPalindrome(self, s: str) -> bool:
        fin="".join(c for c in s if c.isalnum())
        l=0
        r=len(fin)-1
        while l<r:
            if fin[l].lower()!=fin[r].lower():
                return False
            l+=1
            r-=1
        return True