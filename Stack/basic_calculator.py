class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        res, num , sign = 0, 0, 1
        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)
            if ch in '+-':
                res += num * sign
                num = 0
                sign = 1 if ch == '+' else -1
            if ch == '(':
                stack.append(res)
                stack.append(sign)
                res, sign = 0, 1
            if ch == ')':
                res += num * sign
                num = 0
                res *= stack.pop()
                res += stack.pop()

        return res + num * sign

