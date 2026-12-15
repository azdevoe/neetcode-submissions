class Solution:
    def isPalindrome(self, s: str) -> bool:
        rr="".join(c for c in s if c.isalnum())
        i,j=0,len(rr)-1
        while i<j:
            print(s[i],s[j])
            if rr[i].lower()!=rr[j].lower():
                return False
            i+=1
            j-=1
        return True