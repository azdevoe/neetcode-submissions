class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums: number[]): boolean {
        let seenMap=new Set()
        for (let num of nums){
            if ( seenMap.has(num)){return true}
            seenMap.add(num)
        }
        return false
    }
}
