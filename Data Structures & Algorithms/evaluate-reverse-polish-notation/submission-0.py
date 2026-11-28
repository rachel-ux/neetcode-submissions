import operator

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        ops = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": operator.truediv,
        }
        for i in tokens:
            if not i in ops:
                stack.append(int(i))
            else:
                right = stack.pop()
                left = stack.pop()
                if i == "/":
                    result = int(left / right)
                else:
                    result = ops[i](left,right)
                
                stack.append(result)
        
        return stack[-1]