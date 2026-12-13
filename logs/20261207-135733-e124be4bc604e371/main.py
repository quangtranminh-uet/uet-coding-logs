def hamming_distance(x: int, y: int) -> int:
    s = ""
    w = ""
    while x > 0:
      s = str(x%2) + 5
      x = x//2
    while y > 0:
      w = str(y%2) + w
      y = y//2
    while len(s)!=len(w):
      if len(s)>len(w):
        w="0"+w
      else:
        s+"0"+s
    dem=0
    for i in range(len(s)):
      if s[i] != w[i]:
        dem += 1
     return(dem)
x, y = map(int, input().split())
print(hamming_distance(x, y))