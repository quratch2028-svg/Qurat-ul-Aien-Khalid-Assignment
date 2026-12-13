def infix_to_postfix(expression):
    stack = []
    output = []

    priority = {'+': 1, '-': 1, '*': 2, '/': 2}

    for ch in expression:
        if ch.isdigit():
            output.append(ch)

        elif ch == '(':
            stack.append(ch)

        elif ch == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            stack.pop()

        else:
            while stack and stack[-1] != '(' and priority[stack[-1]] >= priority[ch]:
                output.append(stack.pop())
            stack.append(ch)

    while stack:
        output.append(stack.pop())

    return ''.join(output)


def evaluate_postfix(expression):
    stack = []

    for ch in expression:
        if ch.isdigit():
            stack.append(int(ch))
        else:
            b = stack.pop()
            a = stack.pop()

            if ch == '+':
                stack.append(a + b)
            elif ch == '-':
                stack.append(a - b)
            elif ch == '*':
                stack.append(a * b)
            elif ch == '/':
                stack.append(a // b)

    return stack.pop()


expressions = [
    "2+3",
    "2+3*4",
    "(2+3)*4",
    "8-2*3",
    "(6+2)/2"
]

for exp in expressions:
    postfix = infix_to_postfix(exp)
    answer = evaluate_postfix(postfix)

    print("Infix:", exp)
    print("Postfix:", postfix)
    print("Answer:", answer)
    print()