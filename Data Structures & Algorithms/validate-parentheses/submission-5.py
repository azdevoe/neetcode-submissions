class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2 != 0: return False
        stack=[]
        mapper={
            '(':')',
            '{':'}',
            '[':']'
        }
        for char in s:
            if char in mapper:
                stack.append(char)
            else:
                if stack:
                    curr = stack.pop()
                    if mapper[curr] != char:
                        return False
                else:
                    return False
        return True if len(stack)==0 else False