class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in range(len(s)):
            if s[i] in ['[', '{', '(']:
                stack.append(s[i])
            else: 
                if len(stack) == 0: 
                    return False
                prev = stack.pop()
                if not (prev == '[' and s[i] == ']' or prev == '(' and s[i] == ')' or prev == '{' and s[i] == '}'):
                    return False
        
        return len(stack) == 0
            