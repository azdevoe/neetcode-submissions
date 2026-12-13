class Solution {
    /**
     * @param {number[]} nums
     * @param {number} k
     * @return {number[]}
     */
    topKFrequent(nums, k) {
        let mapper = new Map()
        for(let num of nums){
            mapper.set(num,(mapper.get(num)??0)+1)
        }
        
        const yy = Array.from(mapper.entries())
        const ee = yy.sort((a,b)=>{
            return b[1]-a[1]
        })

        let retArr = []
        for(let i = 0;i<k;i++){
            retArr.push(ee[i][0])
        }
        return retArr
    }
}
