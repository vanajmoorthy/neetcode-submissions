class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        map = {
            ')': '(',
            '}': '{',
            ']' : '['
        }

        for char in s:
            if char in map.values():
                stack.append(char)
            elif char in map.keys():
                if not stack:
                    return False
                top_value = stack.pop()
                if top_value != map.get(char):
                    return False
        
        return len(stack) == 0