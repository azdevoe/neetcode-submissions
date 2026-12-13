class Solution:
    def isPalindrome( self, s: str) -> bool:
        if len(s) == 0:
            return False
        print(s)
        new_string="".join(c for c in s if c.isalnum())
        left=0
        right=len(new_string)-1
        while left<=right:
            if new_string[left].lower()!=new_string[right].lower():
                return False
            else:
                left+=1
                right-=1
        return True