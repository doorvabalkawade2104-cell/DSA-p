"""Simulating recursion with an explicit stack (what the call stack does)."""


# 1) Factorial: recursive vs. stack-based
def factorial_recursive(n):
    return 1 if n <= 1 else n * factorial_recursive(n - 1)


def factorial_stack(n):
    stack = []
    while n > 1:          # "calls" are pushed
        stack.append(n)
        n -= 1
    result = 1
    while stack:          # "returns" are popped
        result *= stack.pop()
    return result


# 2) Fibonacci with an explicit stack
def fibonacci_stack(n):
    stack, total = [n], 0
    while stack:
        k = stack.pop()
        if k <= 1:
            total += k
        else:
            stack.append(k - 1)
            stack.append(k - 2)
    return total


# 3) Reverse a string using a stack
def reverse_string(s):
    stack = list(s)
    return "".join(stack.pop() for _ in range(len(stack)))


# 4) Tower of Hanoi without recursion
def hanoi_stack(n, src="A", aux="B", dst="C"):
    moves = []
    stack = [(n, src, aux, dst, False)]
    while stack:
        n, s, a, d, handled = stack.pop()
        if n == 0:
            continue
        if handled:
            moves.append((s, d))
        else:
            # push in reverse order of execution
            stack.append((n - 1, a, s, d, False))
            stack.append((n, s, a, d, True))
            stack.append((n - 1, s, d, a, False))
    return moves


if __name__ == "__main__":
    print("5! recursive:", factorial_recursive(5))
    print("5! stack    :", factorial_stack(5))
    print("fib(7) stack:", fibonacci_stack(7))
    print("Reverse 'hello':", reverse_string("hello"))
    moves = hanoi_stack(3)
    print("Hanoi(3) moves:", len(moves))
    for s, d in moves:
        print(f"  {s} -> {d}")
