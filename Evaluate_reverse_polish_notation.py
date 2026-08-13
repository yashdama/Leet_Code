"""
Problem Statement: 
You are given an array of strings tokens that represents an arithmetic expression in a Reverse Polish Notation.
Evaluate the expression. Return an integer that represents the value of the expression.
"""

"""Approaches:
We can use a stack to evaluate the expression. We will iterate through each token in the array and perform the following steps:
1. If the token is an operand (number), we will push it onto the stack.
2. If the token is an operator (+, -, *, /), we will pop the top two operands from the stack, perform the operation, and push the result back onto the stack.
3. At the end of the iteration, the stack will contain one element, which is the result of the expression.
"""

def eval_rpn(tokens):
    stack = []
    # iterate through each token in the array
    for token in tokens:
        if token in ('+', '-', '*', '/'):
            # pop the top two operands from the stack
            num2 = stack.pop()
            num1 = stack.pop()
            # perform the operation and push the result back onto the stack
            if token == '+':
                stack.append(num1 + num2)
            elif token == '-':
                stack.append(num1 - num2)
            elif token == '*':
                stack.append(num1 * num2)
            elif token == '/':
                # use int() to truncate towards zero
                stack.append(int(float(num1) / num2)) # float is used to handle division of negative numbers correctly.
        else:
            # push the operand onto the stack
            stack.append(int(token))
    # return the final result
    return stack[-1]

tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
print(eval_rpn(tokens)) # Output: 22