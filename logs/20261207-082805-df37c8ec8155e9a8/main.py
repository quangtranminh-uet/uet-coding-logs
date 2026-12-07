def fib(n: int) -> int:
    if n == 0:
        return 0
    if n == 1:
        return 1
    prev2 = 0
    prev1 = 1
    for _ in range(2, n + 1):
        curr = prev 1 + prev2
        prev2 = prev1
        prev1 == curr
     return prev1
n = int(input())
print(fib(n))