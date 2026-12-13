class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number[]}
     */
    twoSum(nums, target) {
        let mapper = new Map()
        for(let i=0;i<nums.length;i++){
            if(mapper.has(target - nums[i])){
                return [i,mapper.get(target-nums[i])]
            }else{
                mapper.set(nums[i],i)
            }
        }
    }
}
