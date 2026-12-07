class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        map = {
            ')': '(',
            '}': '{',
            ']' : '['
        }

        for char in s:
            if char not in map:
                stack.append(char)
            else:
                if not stack:
                    return False
                if stack.pop() != map[char]:
                    return False
        
        return len(stack) == 0