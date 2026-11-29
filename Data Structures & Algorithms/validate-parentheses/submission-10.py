class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        types = {")": "(", "}":"{", "]":"["}

        for char in s:
            if char in types:
                if not stack or stack[-1] != types[char]:
                    return False
                else:    
                    stack.pop()
            else:
                stack.append(char)
            
        return not stack