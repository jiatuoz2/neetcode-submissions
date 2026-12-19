class Solution:
    def isValid(self, s: str) -> bool:
        balance = [0, 0, 0]
        keys = {'[': (0, 1), '{': (1, 1), '(': (2, 1), ']': (0, -1), '}': (1, -1), ')': (2, -1)}
        order = []
        for i in range(len(s)):
            balance[keys[s[i]][0]] += keys[s[i]][1]
            if balance[keys[s[i]][0]] < 0: 
                return False
            
            if s[i] in ['[', '{', '(']:
                order.append(s[i])
            else: 
                prev = order.pop()
                if not (prev == '[' and s[i] == ']' or prev == '(' and s[i] == ')' or prev == '{' and s[i] == '}'):
                    return False
        
        return not any(balance)
            