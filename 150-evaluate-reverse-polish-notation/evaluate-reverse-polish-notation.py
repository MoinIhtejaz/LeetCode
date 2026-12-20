import operator
class Solution(object):
    def evalRPN(self, tokens):
        stack = []
        answer = 0
        tokenSet = set()
        strings = "+-/*"
        for i in strings:
            tokenSet.add(i)
        ops = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": operator.truediv,  
            "%": operator.mod,
            "**": operator.pow
        }

        for i in tokens:
            if i not in tokenSet:
                #means its a number
                stack.append(i)
            else:
                #operator = i
                pop1= int(stack.pop())
                pop2 = int(stack.pop())
                answer = ops[i](pop2, pop1)
                stack.append(answer)

        final_answer = stack.pop()
        return int(final_answer)

                