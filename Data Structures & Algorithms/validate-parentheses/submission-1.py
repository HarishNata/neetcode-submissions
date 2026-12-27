class Solution:
    def isValid(self, s: str) -> bool:
        match = {"(": ")", "[": "]", "{": "}"}
        stack = []
        if len(s) % 2 != 0:
            return False
        
        for c in s:
            if c in match:
                stack.append(c)
            else:
                if not stack: 
                    return False
                if match[stack.pop()] != c:
                    return False
        return not stack

        
        