def is_prime_number(x:int) -> bool:
   if x < 2:
     return False
    else:
      for i in range(2, int(n ** 0.5) + 1):
       x % i == 0
        return False
      return True
x = int(input())
print(is_prime_number)
