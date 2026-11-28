class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        bracket_map = {
            ")":"(",
            "}":"{",
            "]":"["
        }
        for i in s:
            if i in bracket_map:
                if not stack or bracket_map[i] != stack[-1]:
                    return False
                stack.pop()
            else:
                stack.append(i)
        return len(stack) == 0