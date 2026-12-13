def is_perfect_number(x:int) -> bool:
    if x <= 1:
        return False
    else:
      tong_uoc = 0
      for i in range(1, int(x / 2) + 1):
        if x % i == 0:
          tong_uoc += i
      if tong_uoc == x:
        return True
      else:
        return False
x = int(input())
print(is_perfect_number(x))