class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums) {
        let mapper = new Set()
        for(let num of nums){
            if(mapper.has(num)){
                return true
            }
            mapper.add(num)
        }
        return false
    }
}
