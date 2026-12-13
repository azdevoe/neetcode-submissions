class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {
        let map1 =new Map()
        let map2 = new Map()

        if(!(s.length === t.length)){
            return false
        }

        for(let i = 0;i<s.length;i++){
            let hh = s[i]
            let rr = t[i]

            map1.set(hh,(map1.get(hh)|0)+1)
            map2.set(rr,(map2.get(rr)|0)+1)
        }

        for(const [key,value] of map1.entries()){
            if(!map2.has(key)||map2.get(key)!== value){
                return false
            }
        }
        return true
    }
}
