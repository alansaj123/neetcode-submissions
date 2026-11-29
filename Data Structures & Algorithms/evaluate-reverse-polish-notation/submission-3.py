class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for s in tokens:
            if s == "+":
                result = stack[-1] + stack[-2]
                stack.pop()
                stack.pop()
                stack.append(result)

            elif s == "*":
                result = stack[-1] * stack[-2]
                stack.pop()
                stack.pop()
                stack.append(result)
            
            elif s == "/":
                result = int(stack[-2] / stack[-1])
                stack.pop()
                stack.pop()
                stack.append(result)
            
            elif s == "-":
                result = stack[-2] - stack[-1]
                stack.pop()
                stack.pop()
                stack.append(result)
            else:
                stack.append(int(s))

        return stack[0]
            