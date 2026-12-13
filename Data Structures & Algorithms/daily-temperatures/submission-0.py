class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        final=[0]*len(temperatures)
        stack=[]
        for i in range(len(temperatures)):
            while stack and temperatures[stack[-1]] < temperatures[i]:
                curr=stack.pop()
                final[curr]=i-curr
            stack.append(i)
        return final