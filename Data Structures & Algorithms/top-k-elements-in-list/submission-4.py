class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        marp=defaultdict(int)
        for num in nums:
            marp[num]=marp.get(num,0)+1

        tt=list(marp.items())
        ll=sorted(tt,key=lambda x:x[1] ,reverse=True)
        rr=[]
        for i in range(k):
            rr.append(ll[i][0])
        return rr
        