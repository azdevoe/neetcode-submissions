class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {
        let map1 = new Map()
        let map2 = new Map()
        for(let i=0;i<s.length;i++){
            if(map1.has(s[i])){
                let prev = map1.get(s[i])+1
                map1.set(s[i],prev)
            }else{
            map1.set(s[i],1)
            }
        }
        for(let i =0;i<t.length;i++){
            if(map2.has(t[i])){
                let prev =map2.get(t[i])+1
                map2.set(t[i],prev)
            }
            else{

            
            map2.set(t[i],1)
            }
        }
        if(map1.size!== map2.size){
            return false
        }
        for(let [key,value] of map1.entries()){
            if(!map2.has(key)){
                return false
            }

            if(map2.get(key)!== value){
                return false
            }


        }
        return true
    }
}
