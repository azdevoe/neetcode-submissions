class MinStack {
    constructor(val) {
        
        this.arr = []
    }

    /**
     * @param {number} val
     * @return {void}
     */
    push(val) {
        this.arr.push(val)
    }

    /**
     * @return {void}
     */
    pop() {
        this.arr.pop()
    }

    /**
     * @return {number}
     */
    top() {
        if(this.arr.length >0){
             return this.arr[this.arr.length -1]

        }
    }

    /**
     * @return {number}
     */
    getMin() {
        return Math.min(...this.arr)
    }
}
