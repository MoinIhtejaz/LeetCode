class Solution(object):
    def calculate(self, s):
        cur = res =0
        sign = 1
        stack = []
        for char in s :
            if char.isdigit():
                #if 2 numbers instead of 1
                cur = cur * 10 + int(char)
            elif char in ["+", "-"]:
                res = res + (sign * cur)
                sign = 1 if char == '+' else -1
                cur = 0
            elif char == '(':
                stack.append(res)
                stack.append(sign)
                #resetting sign and res for ()
                sign = 1
                res = 0
            elif char == ")":
                res = res + (sign * cur)
                res = res * (stack.pop())
                res = res + stack.pop()
                cur = 0

        return res + sign * cur 
        