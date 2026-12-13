class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        ops={'+','-','*','/'}
        # if len(tokens)==1 and tokens[-1]  not in ops:
        #     return int(tokens[-1])
        finalAns=0
        
        for num in tokens:
            if num not in ops:
                stack.append(num)
            else:
                if stack:
                    op2=stack.pop()
                    if stack:
                        op1=stack.pop()
                        finalAns=self.tinyHelp(op1,num,op2)
                        stack.append(finalAns)
        return int(stack.pop())

    def tinyHelp(self,op11,num,op22):
        ans=0
        op1=int(op11)
        op2=int(op22)
        if num =="+":
            ans =int(op1 + op2)
        elif num == "-":
            ans=int(op1-op2)
        elif num == "*":
            ans=int(op1*op2)
        else:
            ans=int(op1/op2)
        return ans