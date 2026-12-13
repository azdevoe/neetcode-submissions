class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums) {
        let mapper  = new Map()
        for(let num of nums){
            if(mapper.has(num)){
                mapper.set(num,mapper.get(num)+1)
                return true
            }else{
                mapper.set(num,1)
            }
        }
        return false
    }

}
