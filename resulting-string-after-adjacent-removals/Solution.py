class Solution:
    def resultingString(self, s: str) -> str:
        def is_consecutive(a, b):
            return abs(ord(a) - ord(b)) == 1 or abs(ord(a) - ord(b)) == 25

        stack = []
        for c in s:
            if stack and is_consecutive(stack[-1], c):
                stack.pop()
            else:
                stack.append(c)
                
        return ''.join(stack)