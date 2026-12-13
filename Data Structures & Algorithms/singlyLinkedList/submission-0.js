class LinkDesign{
    constructor(val){
        this.val = val
        this.next = LinkDesign|null
    }
}
class LinkedList {
    constructor() {
        this.head = null
        this.tail = null
        this.length = 0
    }

    /**
     * @param {number} index
     * @return {number}
     */
    get(index) {
        let count;
        let temp = this.head;
        if(index>this.length-1 ||!temp||index<0){
            return -1
        }
        for (count=0;count<index;count++){
        temp = temp.next
        }
        return temp.val
    }

    /**
     * @param {number} val
     * @return {void}
     */
    insertHead(val) {
        let newNode = new LinkDesign(val);
        if(!this.head){
            this.head = newNode
            this.tail = newNode
            this.length++
            return
        }
        let temp = this.head;
        newNode.next = temp
        this.head = newNode
        this.length++
    }

    /**
     * @param {number} val
     * @return {void}
     */
    insertTail(val) {
        let newNode = new LinkDesign(val)
        let tail = this.tail
        if(tail === null){
            this.insertHead(val)
        }else{
            tail.next = newNode
            this.tail = newNode
            this.length++
        }
    }

    /**
     * @param {number} index
     * @return {boolean}
     */
    remove(index) {
    // 1. If list is empty (length 0) or index out of bounds, this triggers:
    if (index < 0 || index >= this.length) return false;

    if (index === 0) {
        this.head = this.head.next;
        this.length--;
        if (this.length === 0) this.tail = null;
        return true;
    }

    let prev = this.head;
    for (let i = 0; i < index - 1; i++) {
        prev = prev.next;
    }

    // Update tail BEFORE decrementing length
    if (index === this.length - 1) {
        this.tail = prev;
    }

    prev.next = prev.next.next;
    this.length--;
    return true;
}

    /**
     * @return {number[]}
     */
    getValues() {
        let arr = []
        let temp = this.head
        while(temp){
            arr.push(temp.val)
            temp = temp.next
        }
        return arr
    }

  
}
