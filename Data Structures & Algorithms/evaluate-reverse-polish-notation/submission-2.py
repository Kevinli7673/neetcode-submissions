"""
Given a array tokens that stores a expression in reverse polish notations, return the integer that results from computing the expression
Given reverse polish notation, the operators come after a operand
we can store the expression into a stack, where when we iterate onto a operator we takes the top two indice in the stack and perform the operation
"""
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []
        operators = "+/*-"

        for ops in tokens:
            if ops not in operators:
                stack.append(ops)
            else:
                op1 = stack.pop()
                op2 = stack.pop()
                if ops == '+':
                    stack.append(int(op1) + int(op2))
                elif ops == '-':
                    stack.append(int(op2) - int(op1))
                elif ops == '/':
                    stack.append(int(op2)/int(op1))
                elif ops == '*':
                    stack.append(int(op2) * int(op1))
        
        return int(stack[-1])