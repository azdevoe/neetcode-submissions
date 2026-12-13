class Solution {
    /**
     * @param {string} s
     * @return {boolean}
     */
    isValid(s) {
        if(s.length < 2){
            return false
        }
        let map ={
            "{":"}",
            "(":")",
            "[":"]"
        }
        let arr= []
        for(let i=0;i<s.length;i++){
            let char = s[i]
            let top = arr[arr.length-1]

            if(char in map){
                arr.push(char)
            }else{
                if(map[top]=== char){
                    arr.pop()
                }else{
                    return false
                }
            }
        }
        if(arr.length === 0){
            return true
        }
        return false
    }
}
