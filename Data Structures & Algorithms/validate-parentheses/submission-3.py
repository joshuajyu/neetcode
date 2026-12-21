class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        open_c = {'(', '[', '{'}
        valid = {')': '(', ']': '[', '}': '{'}
        for c in s:
            if c in open_c:
                stack.append(c)
            elif len(stack) == 0 or stack.pop() != valid[c]:
                return False
        if len(stack) != 0:
            return False
        return True
                