class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums) {
        let mapper = new Map()
        for(let i = 0;i<nums.length;i++){
            if(mapper.has(nums[i])){
                let tt = mapper.get(nums[i])
                mapper.set(nums[i],tt+1)
                return true
            }
            else{
            mapper.set(nums[i],0)
            }
            
        }
            return false
    }
}
