class Solution {
    /**
     * @param {string[]} strs
     * @returns {string}
     */
    encode(strs) {
        let retStr = ''
        for(let word of strs){
            retStr += ` ${word.length}#${word}`
        }
        return retStr
    }

    /**
     * @param {string} str
     * @returns {string[]}
     */
    decode(str) {
        let arr = []
        let i =0
        while(i<str.length){
            let hash = str.indexOf('#',i)
            if(hash === -1){
                break
            }
            let wordLength = Number(str.substring(i,hash))
            let wordStart = hash+1
            let wordEnd = wordStart+wordLength
            arr.push(str.substring(wordStart,wordEnd))
            i=wordEnd

        }
        return arr
    }
}
