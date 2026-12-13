class Solution {
    /**
     * @param {number[]} nums
     * @return {number}
     */
    maxSubArray(nums) {
      let final = nums[0]
      let curr= 0
      for (let num of nums){
        curr= Math.max(curr,0)
        curr+=num
        final=Math.max(curr,final)
      }
      return final
    }
}
