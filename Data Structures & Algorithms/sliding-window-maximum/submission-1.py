class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        queue=deque([])
        start=0
        final=[]
        for end in range(len(nums)):
            while queue and  nums[queue[-1]]<nums[end]:
                queue.pop()
            queue.append(end)
            if end>=k-1:
                if queue[0]<end-k+1:
                    queue.popleft()
                final.append(nums[queue[0]])
                start+=1
        return final