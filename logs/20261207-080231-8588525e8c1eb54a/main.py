def is_prime_number(x:int) -> bool:
    if x < 2:
        return  False
    i = 2
    while i * i <= x:
       if x % i == 0:
           return False
  x = int(input())
print(is_prime_number(x))